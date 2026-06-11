from src.app import activities


def test_get_activities_returns_all_activities(client):
    # Arrange

    # Act
    response = client.get("/activities")
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert set(payload.keys()) == set(activities.keys())


def test_get_activities_has_expected_fields(client):
    # Arrange

    # Act
    response = client.get("/activities")
    payload = response.json()

    # Assert
    sample_activity = payload["Chess Club"]
    assert set(sample_activity.keys()) == {
        "description",
        "schedule",
        "max_participants",
        "participants",
    }
    assert isinstance(sample_activity["participants"], list)
