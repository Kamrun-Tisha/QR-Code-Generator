import QRGEN


def user_input():
    user = input(
        "Would you like to make a QR code to a site? Y/N: "
    ).strip().upper()

    if user == "Y":
        website = input("Enter the website URL: ").strip()

        if len(website) == 0:
            print("Error: URL cannot be empty.")
        else:
            try:
                output_file = QRGEN.generate_qr_code(website)
                print("QR code saved as:", output_file)
            except Exception as error:
                print("Could not create QR code:", error)

    elif user == "N":
        print("Goodbye!")

    else:
        print("Invalid choice. Please enter Y or N.")


def main():
    user_input()


if __name__ == "__main__":
    main()
