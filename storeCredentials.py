"""
____________________________________________________________________
storeCredentials.py

 Purpose:   This script creates credentials in Windows Credential
 Manager if they do not already exist using the keyring library.

Author: GTG, mDiMattina  
3/5/2026
____________________________________________________________________

"""

import keyring
import getpass

# Ask the user to name the new credential
credentialName = input("Enter the name of the credential to be saved in Windows Credential Manager. (Not case sensitive)\nName: ").strip()

if not credentialName:
    raise ValueError("Service name cannot be empty.")

# Check to see if the credential already exists in Windows Credential Manager
existingCredential = keyring.get_credential(credentialName, None)

if existingCredential:
    print(f"\n✓ Credential for '{credentialName}' already exists and is ready to use.")

else:
    print(f"\nPlease enter the item details.")

    # Prompt the user to pass in the username and password
    username = input("Enter the username: ").strip()
    if not username:
        raise ValueError("The username cannot be empty.")

    password = getpass.getpass("Enter the password: ")
    if not password:
        raise ValueError("The password cannot be empty.")

    # Store the credential securely in Windows Credential Manager
    keyring.set_password(credentialName, username, password)

    print(f"\n✓ New credential saved successfully to Windows Credential Manager.")
    print(f"  Service : {credentialName}")
    print(f"  Username: {username}")
    print(f"  Password: [stored securely]\n")
