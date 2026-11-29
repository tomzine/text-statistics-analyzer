from unittest.mock import Mock
from sqlalchemy.exc import SQLAlchemyError

from fastapi_app.main import app
from fastapi_app.database import get_db
from fastapi_app.security import get_current_user
from fastapi_app.models import UserDB


# create fake teacher
def fake_teacher ():
    user = UserDB()

    user.id = 1
    user.email = "faketecher@gmail.com"
    user.is_active = True
    user.role = "teacher"

    return user


def test_get_student_database_error(client):

    mock_db = Mock()
    mock_db.get.side_effect = SQLAlchemyError(
        "SECRET_DATABASE_INFORMATION"
    )

    def fake_get_db():
        yield mock_db

    previous_db_override = app.dependency_overrides.get(get_db)
    previous_user_override = app.dependency_overrides.get(get_current_user)

    app.dependency_overrides[get_db] = fake_get_db
    app.dependency_overrides[get_current_user]= fake_teacher

    try:
        response = client.get("/students/1")

        assert response.status_code == 500
        assert "SECRET_DATABASE_INFORMATION" not in response.text
    finally:

        if previous_db_override is not None:
        
            app.dependency_overrides[get_db] = previous_db_override

        else:
            app.dependency_overrides.pop(get_db, None)

        if previous_user_override is not None:
        
            app.dependency_overrides[get_current_user] = previous_user_override

        else:
            app.dependency_overrides.pop(get_current_user, None)       
