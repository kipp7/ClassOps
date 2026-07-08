# API Overview

ClassApp exposes JSON APIs under the `/classapi` prefix.

## Health

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Return service liveness status |

## Authentication

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/classapi/register` | Create a student account |
| `POST` | `/classapi/login` | Authenticate and return a signed token |
| `POST` | `/classapi/forgot-password` | Send a password reset link |
| `POST` | `/classapi/reset-password` | Reset password with a token |
| `POST` | `/classapi/send-email-code` | Send a verification code |
| `POST` | `/classapi/reset-password-by-code` | Reset password with email code |

Admin-only routes expect the token in the `Authorization` header. Both raw tokens and `Bearer <token>` are accepted.

## Users

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/classapi/users` | List users |
| `POST` | `/classapi/set_role` | Update a user's role |
| `POST` | `/classapi/set_committee_type` | Update committee type |

## Notices

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/classapi/notices` | List notices |
| `POST` | `/classapi/notices` | Create a notice |
| `DELETE` | `/classapi/notices/<id>` | Delete a notice |
| `GET` | `/classapi/notice_categories` | List notice categories |
| `POST` | `/classapi/notice_categories` | Create a category |
| `DELETE` | `/classapi/notice_categories/<id>` | Delete a category |

## Activities

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/classapi/activities` | List activities |
| `POST` | `/classapi/activities` | Create an activity |
| `DELETE` | `/classapi/activities/<id>` | Delete an activity |

## Attendance

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/classapi/applications` | List leave applications |
| `POST` | `/classapi/inform` | Submit a leave application |
| `POST` | `/classapi/acknowledge` | Mark an application acknowledged |
| `POST` | `/classapi/approve` | Approve or reject an application |
| `GET` | `/classapi/export` | Export attendance data as CSV |
| `GET` | `/classapi/current_monitor` | Get the current weekly monitor |
| `POST` | `/classapi/monitor_list/batch` | Replace monitor rotation list |

## Courses and Enrollments

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/classapi/courses` | List courses |
| `GET` | `/classapi/courses/<id>` | Get course detail |
| `POST` | `/classapi/courses` | Create a course |
| `PUT` | `/classapi/courses/<id>` | Update a course |
| `DELETE` | `/classapi/courses/<id>` | Delete a course |
| `GET` | `/classapi/enrollments` | List enrollments by student or course |
| `POST` | `/classapi/enrollments` | Enroll in a course |
| `DELETE` | `/classapi/enrollments` | Drop a course |

## Uploads

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/classapi/upload` | Upload an allowed document/archive file |

Allowed extensions: `doc`, `docx`, `xls`, `xlsx`, `pdf`, `zip`, `rar`.
