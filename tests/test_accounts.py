from app.accounts import *
from dataclasses import replace
def test_authentication():
    p=Principal("a","agent","kindia")
    a=Account(p,password_hash("test password 123"))
    assert authenticate(a,"test password 123")==p
    assert authenticate(a,"wrong password 123") is None
    assert authenticate(replace(a,principal=replace(p,active=False)),"test password 123") is None
    assert password_hash("test password 123")!=a.password_digest
