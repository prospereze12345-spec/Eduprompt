import json
from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from users.models import MagicLoginToken
from quiz_generator.models import QuizSubscription


User = get_user_model()


class HealthEndpointTests(TestCase):
    def test_health_endpoint_returns_ok(self):
        response = self.client.get(reverse("health_check"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")


class SignupEndpointTests(TestCase):
    @patch("users.views.send_welcome_email_async")
    def test_signup_creates_user_and_logs_them_in(self, send_welcome_email):
        response = self.client.post(
            reverse("ajax_signup"),
            {"username": "student_one", "email": "STUDENT@example.com", "password": "Strong-Password-2026!"},
        )
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(username="student_one")
        self.assertEqual(user.email, "student@example.com")
        self.assertTrue(self.client.session.get("_auth_user_id"))
        send_welcome_email.assert_called_once_with(user.id)

    def test_signup_rejects_missing_fields(self):
        response = self.client.post(reverse("ajax_signup"), {"username": "student"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_signup_rejects_honeypot_submission(self):
        response = self.client.post(
            reverse("ajax_signup"),
            {
                "username": "bot",
                "email": "bot@example.com",
                "password": "Strong-Password-2026!",
                "honeypot": "filled-by-bot",
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(User.objects.filter(username="bot").exists())

    @patch("users.views.send_welcome_email_async")
    def test_signup_rejects_duplicate_email(self, send_welcome_email):
        User.objects.create_user(username="existing", email="existing@example.com", password="Strong-Password-2026!")
        response = self.client.post(
            reverse("ajax_signup"),
            {"username": "new-user", "email": "EXISTING@example.com", "password": "Strong-Password-2026!"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(User.objects.count(), 1)
        send_welcome_email.assert_not_called()


class MagicLoginTokenModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="magic-user", email="magic@example.com", password="test-pass")

    def test_token_is_valid_within_ten_minutes(self):
        token = MagicLoginToken.objects.create(user=self.user)
        self.assertFalse(token.is_expired())

    def test_token_expires_after_ten_minutes(self):
        token = MagicLoginToken.objects.create(user=self.user)
        expired_at = token.created_at + timedelta(minutes=10, seconds=1)
        with patch("users.models.timezone.now", return_value=expired_at):
            self.assertTrue(token.is_expired())


class QuizSubscriptionModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="quiz-user", email="quiz@example.com", password="test-pass")

    def test_trial_defaults_to_three_quizzes(self):
        subscription = QuizSubscription.objects.create(user=self.user)
        self.assertEqual(subscription.quizzes_limit, 3)
        self.assertEqual(subscription.quizzes_left(), 3)
        self.assertTrue(subscription.is_active())

    def test_use_quiz_increments_usage(self):
        subscription = QuizSubscription.objects.create(user=self.user)
        self.assertTrue(subscription.use_quiz())
        subscription.refresh_from_db()
        self.assertEqual(subscription.quizzes_used, 1)
        self.assertEqual(subscription.quizzes_left(), 2)

    def test_use_quiz_does_not_exceed_limit(self):
        subscription = QuizSubscription.objects.create(user=self.user, quizzes_limit=1, quizzes_used=1)
        self.assertFalse(subscription.use_quiz())
        subscription.refresh_from_db()
        self.assertEqual(subscription.quizzes_used, 1)

    def test_activate_paid_plan_resets_usage(self):
        subscription = QuizSubscription.objects.create(user=self.user, quizzes_used=3)
        subscription.activate_plan("standard_ng")
        self.assertEqual(subscription.plan, "standard_ng")
        self.assertEqual(subscription.quizzes_limit, 50)
        self.assertEqual(subscription.quizzes_used, 0)
        self.assertIsNotNone(subscription.expiry_date)

    def test_expired_subscription_is_inactive(self):
        subscription = QuizSubscription.objects.create(
            user=self.user,
            expiry_date=timezone.now() - timedelta(days=1),
        )
        self.assertFalse(subscription.is_active())


class QuizStatusViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="status-user", email="status@example.com", password="test-pass")

    def test_quiz_status_requires_login(self):
        self.assertEqual(self.client.get(reverse("quiz_status")).status_code, 302)

    def test_quiz_status_returns_trial_for_logged_in_user(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("quiz_status"))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])
        self.assertEqual(response.json()["quiz_left"], 3)


class ProjectWriterValidationTests(TestCase):
    def test_project_writer_rejects_invalid_json(self):
        response = self.client.post(reverse("generate_project"), data="{invalid", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "Invalid JSON format.")

    def test_project_writer_requires_a_question(self):
        response = self.client.post(
            reverse("generate_project"),
            data=json.dumps({"question": "   "}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "No project idea provided.")
