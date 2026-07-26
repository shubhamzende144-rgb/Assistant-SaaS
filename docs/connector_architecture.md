# Connector System Architecture

## Overview
CampusAI provides a unified connector framework to integrate higher education systems.

## Base Interface (`BaseConnector`)
Every connector implements:
- `test_connection() -> bool`
- `fetch_records(limit: int) -> List[Dict]`
- `sync() -> Dict[str, Any]`
- `get_status() -> str`

## Built-In Connectors
- **WebsiteConnector**: Scrapes public web pages.
- **ERPConnector**: Connects to campus ERP (Attendance, Grades, Fees).
- **LibraryConnector**: Syncs catalog books and availability.
- **EmailConnector**: Fetches official email announcements.
- **LMSConnector**: Connects to Canvas, Moodle, or Blackboard.
- **DocumentConnector**: Syncs local storage files.
- **GoogleDriveConnector**: Syncs Google Workspace shared folders.
- **MS365Connector**: Syncs Microsoft SharePoint / OneDrive files.
