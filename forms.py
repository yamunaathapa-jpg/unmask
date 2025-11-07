from flask_wtf import FlaskForm
from wtforms import (
    StringField, PasswordField, SubmitField, FileField, BooleanField, SelectField
)
from wtforms.validators import (
    DataRequired, Email, Length, EqualTo, Regexp, Optional
)
from flask_wtf.file import FileAllowed, FileRequired

PASSWORD_RULE = Regexp(
    r'^(?=.[a-z])(?=.[A-Z])(?=.*\d).{8,}$',
    message="Password must be 8+ chars with at least one uppercase, one lowercase, and one digit."
)

ZIP_RULE = Regexp(
    r'^[0-9A-Za-z\- ]{3,10}$',
    message="Please provide a valid zip/postal code."
)

STATE_CHOICES = [
    ("", "Choose..."),
    ("Province 1", "Province 1"),
    ("Madhesh", "Madhesh"),
    ("Bagmati", "Bagmati"),
    ("Gandaki", "Gandaki"),
    ("Lumbini", "Lumbini"),
    ("Karnali", "Karnali"),
    ("Sudurpashchim", "Sudurpashchim"),
]

class SignUpForm(FlaskForm):
    # Profile (Bootstrap example fields)
    first_name = StringField("First name", validators=[DataRequired(), Length(min=2, max=80)])
    last_name  = StringField("Last name",  validators=[DataRequired(), Length(min=2, max=80)])
    username   = StringField("Username",   validators=[DataRequired(), Length(min=3, max=80)])
    city       = StringField("City",       validators=[DataRequired(), Length(min=2, max=120)])
    state      = SelectField("State",      choices=STATE_CHOICES, validators=[DataRequired()])
    zip_code   = StringField("Zip",        validators=[DataRequired(), ZIP_RULE])
    agree      = BooleanField("Agree to terms and conditions", validators=[DataRequired(message="You must agree.")])

    # Auth
    email      = StringField("Email",      validators=[DataRequired(), Email(), Length(max=255)])
    password   = PasswordField("Password", validators=[DataRequired(), PASSWORD_RULE])
    confirm    = PasswordField("Confirm password", validators=[DataRequired(), EqualTo("password")])

    submit     = SubmitField("Create account")

class SignInForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Sign in")

class UploadForm(FlaskForm):
    image = FileField(
        "Upload face image",
        validators=[FileRequired(), FileAllowed(["png", "jpg", "jpeg"], "Images only!")]
    )
    submit = SubmitField("Analyze")