from unittest import mock

from django.test import TestCase

from push_notifications.models import WNSDevice


class WNSModelTestCase(TestCase):
	def test_queryset_send_message_passes_application_id(self):
		WNSDevice.objects.create(registration_id="uri-a", application_id="app-a")
		WNSDevice.objects.create(registration_id="uri-b", application_id="app-b")

		with mock.patch("push_notifications.wns.wns_send_bulk_message", return_value=[]) as p:
			WNSDevice.objects.all().send_message("Hello")

		self.assertEqual(p.call_count, 2)
		calls = {
			call.kwargs["application_id"]: call.kwargs["uri_list"]
			for call in p.call_args_list
		}
		self.assertEqual(calls, {"app-a": ["uri-a"], "app-b": ["uri-b"]})
