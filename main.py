from models.user import User

def main():
    user = User("John Doe", "john.doe@example.com")
    print(user.name)
    print(user.email)

if __name__ == "__main__":
    main()