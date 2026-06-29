# Document Control Prototype

This project is a simple Python CLI prototype for managing controlled documents. It demonstrates basic document control features commonly used in quality management systems.

## Objective

The objective of this prototype is to simulate document control activities such as document creation, version tracking, approval status management, document retrieval, and listing controlled documents.

## ISO 9001 Document Control Context

ISO 9001 emphasizes control of documented information to ensure that documents are properly identified, reviewed, approved, updated, available when needed, and protected from unintended use.

This prototype demonstrates a simplified version of those concepts through metadata tracking and approval status control.

## Features

The prototype supports:

1. Create or upload a new document record
2. Add a new version to an existing document
3. Approve a document
4. Retrieve document details and version history
5. List all controlled documents with current version and status

## Files Included

- `document_control.py` - Python CLI prototype source code
- `documents.json` - JSON file used to store controlled document metadata
- `README.md` - Setup and usage instructions

## Document Metadata Schema

Each controlled document includes:

- Document ID
- Title
- Author
- Current version
- Approval status
- Created date
- Last updated date
- Version history

Each version record includes:

- Version number
- Change summary
- Updated by
- Updated date
- Status

## How to Run

Make sure Python is installed.

Run the script:

    python3 document_control.py

## Menu Options

After running the script, the following options are available:

    1. Create / Upload New Document
    2. Add New Version
    3. Approve Document
    4. Retrieve Document
    5. List Controlled Documents
    6. Exit

## Demonstration Scenario

The sample `documents.json` file includes an initial document:

    DOC001 - Quality Manual - Version 1.0 - Draft

Example actions:

1. List controlled documents
2. Add version 2.0 for DOC001
3. Approve DOC001
4. Retrieve DOC001 to view version history
5. List documents again to confirm current version and status

Expected result:

    DOC001 | Quality Manual | Version 2.0 | Status: Approved

## Notes

This is a lightweight prototype and uses JSON file storage instead of a database. It is designed to demonstrate basic document control concepts such as versioning, approval workflow, retrieval, and controlled document listing.