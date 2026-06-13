import difflib
import json

path="data.json"
with open(path,"r") as f:
    co=json.load(f)

while True:

    user = input("Ask me: ").lower()

    if user == "bye":
        print("Bot: Goodbye!")
        break

    elif user in co:
        print("Bot:", co[user])

    else:

        matches = difflib.get_close_matches(
            user,
            co.keys(),
            n=1,
            cutoff=0.6
        )

        if matches:

            su = matches[0]

            chos = input(
                f"Did you mean '{su}'? yes/no: "
            ).lower()

            if chos == "yes":
                print("Bot:", co[su])

            else:
                print("Bot: Please try again.")

        else:
            print("Bot: No similar question found.")