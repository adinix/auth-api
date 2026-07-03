# Authentication Api
A small flask authentication REST API that stores users as JSON files on disk using polymorphism if you want to change the database.Passwords are hashed with bcrypt, and generating JWT for user after success login.


## I used these stacks in my project

  - Flask
  - Pydantic
  - bcrypt
  - pyjwt 

## Instruction
1. Clone the repo
2. Create virtual environment:<br>
  `python -m venv <name>`
3. Install dependencies:<br>
`pip install -r requirements.txt`
4. Create .env file(an example in project .env.example)
5. Run the app<br>
`python run.py`

## API Endpoints
- /api/v1/user/register - Post
- /api/v1/user/login - Post
- /api/v1/user/profile - Post

## Example
### User regitration<br>
```
curl --location 'http://localhost:8000/api/v1/user/login' \
--header 'Content-Type: application/json' \
--data '{
  "username" : "Elena",
  "password" : "1234567"  
}'
```
### User profile<br>

```
Authorization: Bearer <user_token>
```
