"""
Document Control Prototype

This script is a simple CLI-based prototype for managing controlled documents.
It supports:
1. Creating/uploading a new document record
2. Adding a new version to an existing document
3. Approving a document
4. Retrieving document details
5. Listing all controlled documents

Data is stored in documents.json.
"""

import json
from datetime import date


DATA_FILE = "documents.json"


def load_documents():
    """Load document records from JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_documents(documents):
    """Save document records to JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=2)


def find_document(documents, document_id):
    """Find a document by document ID."""
    for document in documents:
        if document["document_id"] == document_id:
            return document
    return None


def create_document():
    """Create or simulate upload of a new controlled document."""
    documents = load_documents()

    document_id = input("Enter Document ID: ").strip()
    title = input("Enter Document Title: ").strip()
    author = input("Enter Author Name: ").strip()

    if find_document(documents, document_id):
        print("Error: Document ID already exists.")
        return

    today = str(date.today())

    new_document = {
        "document_id": document_id,
        "title": title,
        "author": author,
        "current_version": "1.0",
        "approval_status": "Draft",
        "created_date": today,
        "last_updated": today,
        "versions": [
            {
                "version": "1.0",
                "change_summary": "Initial document upload",
                "updated_by": author,
                "updated_date": today,
                "status": "Draft"
            }
        ]
    }

    documents.append(new_document)
    save_documents(documents)

    print("Document created successfully.")


def add_version():
    """Add a new version to an existing document."""
    documents = load_documents()

    document_id = input("Enter Document ID to version: ").strip()
    document = find_document(documents, document_id)

    if not document:
        print("Error: Document not found.")
        return

    new_version = input("Enter New Version Number: ").strip()
    change_summary = input("Enter Change Summary: ").strip()
    updated_by = input("Updated By: ").strip()
    today = str(date.today())

    version_record = {
        "version": new_version,
        "change_summary": change_summary,
        "updated_by": updated_by,
        "updated_date": today,
        "status": "Draft"
    }

    document["versions"].append(version_record)
    document["current_version"] = new_version
    document["approval_status"] = "Draft"
    document["last_updated"] = today

    save_documents(documents)

    print("New document version added successfully.")


def approve_document():
    """Approve the current version of a document."""
    documents = load_documents()

    document_id = input("Enter Document ID to approve: ").strip()
    document = find_document(documents, document_id)

    if not document:
        print("Error: Document not found.")
        return

    document["approval_status"] = "Approved"
    document["last_updated"] = str(date.today())

    if document["versions"]:
        document["versions"][-1]["status"] = "Approved"

    save_documents(documents)

    print("Document approved successfully.")


def retrieve_document():
    """Display full details for one document."""
    documents = load_documents()

    document_id = input("Enter Document ID to retrieve: ").strip()
    document = find_document(documents, document_id)

    if not document:
        print("Error: Document not found.")
        return

    print("\nDocument Details")
    print("----------------")
    print(f"Document ID: {document['document_id']}")
    print(f"Title: {document['title']}")
    print(f"Author: {document['author']}")
    print(f"Current Version: {document['current_version']}")
    print(f"Approval Status: {document['approval_status']}")
    print(f"Created Date: {document['created_date']}")
    print(f"Last Updated: {document['last_updated']}")

    print("\nVersion History")
    print("---------------")
    for version in document["versions"]:
        print(f"Version: {version['version']}")
        print(f"Change Summary: {version['change_summary']}")
        print(f"Updated By: {version['updated_by']}")
        print(f"Updated Date: {version['updated_date']}")
        print(f"Status: {version['status']}")
        print("")


def list_documents():
    """List all controlled documents with current version and status."""
    documents = load_documents()

    if not documents:
        print("No controlled documents found.")
        return

    print("\nControlled Documents")
    print("--------------------")
    for document in documents:
        print(
            f"{document['document_id']} | "
            f"{document['title']} | "
            f"Version {document['current_version']} | "
            f"Status: {document['approval_status']}"
        )


def show_menu():
    """Display menu options."""
    print("\nDocument Control Prototype")
    print("==========================")
    print("1. Create / Upload New Document")
    print("2. Add New Version")
    print("3. Approve Document")
    print("4. Retrieve Document")
    print("5. List Controlled Documents")
    print("6. Exit")


def main():
    """Main menu loop."""
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            create_document()
        elif choice == "2":
            add_version()
        elif choice == "3":
            approve_document()
        elif choice == "4":
            retrieve_document()
        elif choice == "5":
            list_documents()
        elif choice == "6":
            print("Exiting document control prototype.")
            break
        else:
            print("Invalid option. Please select a valid menu number.")


if __name__ == "__main__":
    main()