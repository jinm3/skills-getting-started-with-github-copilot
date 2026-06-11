def test_signup_adds_participant_to_activity(client):
    # Arrange
    email = "new.student@mergington.edu"

    # Act
    signup_response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]

    # Assert
    assert signup_response.status_code == 200
    assert signup_response.json()["message"] == f"Signed up {email} for Chess Club"
    assert email in participants


def test_signup_rejects_duplicate_registration(client):
    # Arrange
    email = "dup.student@mergington.edu"

    # Act
    first_response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    second_response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )

    # Assert
    assert first_response.status_code == 200
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == f"{email} is already signed up for Chess Club"


def test_signup_returns_not_found_for_unknown_activity(client):
    # Arrange

    # Act
    response = client.post(
        "/activities/Unknown%20Club/signup",
        params={"email": "student@mergington.edu"},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
