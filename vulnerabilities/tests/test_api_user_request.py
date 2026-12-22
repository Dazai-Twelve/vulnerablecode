#
# Copyright (c) nexB Inc. and others. All rights reserved.
# VulnerableCode is a trademark of nexB Inc.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/vulnerablecode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

from unittest.mock import patch

import pytest
from django.core.cache import cache
from django.urls import reverse

from vulnerabilities.models import ApiUser


@pytest.mark.django_db
@patch("vulnerabilities.forms.AltchaField.validate", return_value=None)
def test_api_key_request_with_existing_email_shows_error(mock_validate, client):
    cache.clear()
    url = reverse("api_user_request")
    data = {"email": "user@example.com"}
    error_message = "Email is invalid or already taken"

    response = client.post(url, data=data, follow=True)
    assert response.redirect_chain == [(url, 302)]
    assert error_message not in response.content.decode()
    assert ApiUser.objects.filter(email="user@example.com").count() == 1

    response = client.post(url, data=data, follow=True)
    assert response.redirect_chain == [(url, 302)]
    assert error_message in response.content.decode()
    assert ApiUser.objects.filter(email="user@example.com").count() == 1
