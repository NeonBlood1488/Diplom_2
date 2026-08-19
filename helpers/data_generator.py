from faker import Faker
import random

fake = Faker(locale="ru_RU")

RUSSIAN_DOMAINS = ["yandex.ru", "mail.ru", "gmail.com", "inbox.ru", "list.ru", "bk.ru"]

def generate_random_email(domain=None):

    if domain is None:
        domain = random.choice(RUSSIAN_DOMAINS)
    local_part = fake.user_name()
    return f"{local_part}@{domain}"

def generate_random_password(length=10):
    return fake.password(length=length, special_chars=False, digits=True, upper_case=True, lower_case=True)

def generate_random_name():
    return fake.first_name()