def parse(response: dict) -> list[str]:
    users: dict = response.get('people').get('result')
    people_logins: list[str] = []
    for user in users:
        if not user.get('is_robot'):
            people_logins.append(user.get('login'))
    return people_logins
