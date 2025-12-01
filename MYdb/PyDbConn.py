import sqlite3
import json
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from Utilities.util import first_chunk_embed_store


DB_NAME = "ticket_details.db"


def store_all_chunk():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, title, description, resolution FROM tickets")
    rows = cur.fetchall()

    conn.close()
    rows_data = [dict(row) for row in rows]
    res = first_chunk_embed_store(rows_data)
    return res


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Enables dict-style rows
    return conn


def create_tickets_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY,
            title TEXT,
            description TEXT,
            resolution TEXT
        )
    """
    )

    conn.commit()
    conn.close()


def fetch_all_tickets():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, title, description, resolution FROM tickets")
    rows = cur.fetchall()

    conn.close()

    # Convert sqlite rows → dict
    return [dict(row) for row in rows]


def insert_ticket(title, desc, res):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO tickets (title, description, resolution)
        VALUES (?,?,?)
    """,
        (title, desc, res),
    )

    conn.commit()
    conn.close()


def seed_sample_data():
    sample_tickets = [
        (
            "Login Failed - Invalid Credentials",
            "User receives 'Invalid credentials' error during login. Causes include incorrect username or password, Caps Lock enabled, nonexistent or deactivated account, or session not refreshed after password change.",
            "Verify credentials, turn off Caps Lock, use Forgot Password if needed, reset password, and contact support if unresolved.",
        ),
        (
            "Password Reset Not Working",
            "User clicks Forgot Password but does not receive reset email. Causes include wrong email on file, spam filtering, email delays, system lock after multiple requests or deactivated email.",
            "Check spam folder, whitelist noreply email, wait 15 mins, verify email, retry from different browser, and contact support if unresolved.",
        ),
        (
            "Two-Factor Authentication (2FA) Not Working",
            "2FA code not received or expired. Phone/email incorrect, service delay, expired code, incorrect format, or wrong device time.",
            "Verify contact info, request new code, check system time, disable and re-enable 2FA, add recovery method, and contact support.",
        ),
        (
            "Account Locked After Multiple Failed Login Attempts",
            "Account locked after multiple incorrect login attempts triggered security lock or suspicious activity flag.",
            "Wait 30 minutes, verify credentials, reset password using Forgot Password, verify login location, and contact support if unlock fails.",
        ),
        (
            "Database Connection Timeout",
            "Application shows database timeout. Possible server downtime, network issues, overload, firewall blocks, or expired credentials.",
            "Check internet, refresh page, clear browser cache, retry after recovery, check system alerts, and contact support if persists.",
        ),
        (
            "Slow Query Performance",
            "Reports or pages take over 30 seconds to load due to large datasets, missing indexes, concurrent load, or inefficient queries.",
            "Reduce data range, refresh once, use off-peak hours, apply filters, reduce columns, or schedule reports.",
        ),
        (
            "Data Synchronization Error",
            "Inconsistent data between modules caused by background sync delays, stale caches, or conflicting updates.",
            "Wait for sync to finish, clear cache, refresh, re-login, note conflicting modules, and contact support if unresolved.",
        ),
        (
            "Backup Failed or Missing",
            "Scheduled backups fail due to low disk space, locked databases, disabled jobs, or corrupted data.",
            "Check disk space, review logs, verify backup service, rerun manual backup, verify file creation, perform restore test, escalate if needed.",
        ),
        (
            "API Response Error (500/502/503)",
            "API returns server-side errors due to restarts, heavy loads, DB connection failures, or coding exceptions.",
            "Wait and retry, check API endpoint, ensure proper authentication headers, verify request format, reduce rate calls, and contact support.",
        ),
        (
            "API Rate Limit Exceeded",
            "API returns HTTP 429 due to excessive request frequency or batch processing overload.",
            "Pause requests, wait for reset window, batch calls, use caching/webhooks, apply backoff logic, or request higher rate limits.",
        ),
        (
            "CORS Error",
            "Cross-origin requests blocked due to missing or incorrect CORS configurations or different frontend/API ports.",
            "Verify domain/port match, update CORS headers or wildcards, allow OPTIONS requests, test via API tools, and notify backend team.",
        ),
        (
            "Invalid or Expired Authentication Token",
            "API requests fail from expired, malformed, or missing tokens or environment mismatch.",
            "Re-login, request new token, verify Authorization header, clear session storage, refresh API keys, and contact support if needed.",
        ),
        (
            "Page Not Loading or Blank Screen",
            "User sees white screen or infinite spinner caused by JS errors, cache issues, missing resources, or slow APIs.",
            "Refresh page, clear cache, disable extensions, try different browser/network, check console errors, and contact support if unresolved.",
        ),
        (
            "UI Display Issues",
            "UI elements misaligned due to incompatible screen sizes, outdated CSS, zoom scaling, or extensions.",
            "Hard refresh, reset zoom, clear cache, disable extensions, test browser compatibility, and provide screenshots to support.",
        ),
        (
            "Form Submission Failed",
            "Form fails to submit from missing required fields, validation errors, expired sessions, or API failures.",
            "Ensure fields are complete, validate input formats, retry on stable connection, use different browser, and contact support.",
        ),
        (
            "Data Not Displaying in Tables",
            "No rows visible due to filters, permission issues, narrow column views, or sync delays.",
            "Refresh page, reset filters, check permissions, expand date range, scroll columns, export data, or contact support.",
        ),
        (
            "Application Running Slowly",
            "Slowness caused by high CPU usage, too many open tabs/apps, insufficient RAM, or network issues.",
            "Close unused apps, restart browser, clear cache, reduce reports data size, update browser, or contact support.",
        ),
        (
            "High Memory Usage / RAM Leak",
            "App memory usage increases leading to slowness or crashes from memory leaks or excessive caching.",
            "Restart app/system, monitor task manager, limit tabs, use pagination, clear cache, and contact development team.",
        ),
        (
            "Server Request Timeout",
            "Operations exceed server timeout limits due to heavy processing, database complexity, or network latency.",
            "Retry during off-peak hours, reduce dataset size, break tasks into parts, use async processing or batch jobs.",
        ),
        (
            "Batch Job Delays",
            "Batch jobs stuck or queued due to scheduler overload or resource constraints.",
            "Monitor queue, resubmit jobs, schedule off-peak, reduce batch size, request priority escalation.",
        ),
        (
            "File Upload Failed",
            "Uploads fail due to file size/type limits, locked files, bad connections, or antivirus blocking.",
            "Verify size/type, compress files, upload from different browser/network, clear cache, or contact support.",
        ),
        (
            "File Download Issues",
            "Downloads fail or are corrupted from server missing files, network interruptions, or permission errors.",
            "Retry download, clear cache, verify permissions, change browser, ensure stable connection, or request regeneration.",
        ),
        (
            "Email Notifications Missing",
            "Notifications delayed or missing due to disabled settings, invalid email address, spam blocking, or service delays.",
            "Enable notifications, whitelist email, clear inbox space, send test notifications, and contact support.",
        ),
        (
            "Permission Denied Error",
            "Unauthorized errors caused by outdated roles, missing permissions, or propagation delays.",
            "Verify role assignments, re-login, contact admin, wait for updates to propagate, request permission audits.",
        ),
        (
            "Session Expired Suddenly",
            "Session termination from inactivity timeouts, simultaneous logins, cookie clears, or token expiration.",
            "Log in again, verify device sessions, enable remember-me options, save drafts frequently, and request longer timeout settings.",
        ),
    ]
    conn = get_connection()
    cur = conn.cursor()

    cur.executemany(
        """
        INSERT INTO tickets(title, description, resolution)
        VALUES (?, ?, ?)
    """,
        sample_tickets,
    )

    conn.commit()
    conn.close()
    print("✅ Real document data inserted successfully")


if __name__ == "__main__":
    # create_tickets_table()
    # seed_sample_data()
    # store_all_chunk()
    print(fetch_all_tickets())
