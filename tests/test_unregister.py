def test_unregister_removes_participant_from_activity(client):
    # Arrange
    email = "temp.remove@mergington.edu"
    client.post("/activities/Chess%20Club/signup", params={"email": email})

    # Act
    unregister_response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": email},
    )
    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]

    # Assert
    assert unregister_response.status_code == 200
    assert unregister_response.json()["message"] == f"Unregistered {email} from Chess Club"
    assert email not in participants


def test_unregister_returns_not_found_for_unknown_activity(client):
    # Arrange

    # Act
    response = client.delete(
        "/activities/Unknown%20Club/participants",
        params={"email": "student@mergington.edu"},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_returns_not_found_for_non_participant(client):
    # Arrange
    email = "not.enrolled@mergington.edu"

    # Act
    response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == f"{email} is not signed up for Chess Club"
