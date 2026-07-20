# Feedback Review

| Date | Reviewer | Features | Feedback | Feedback | Update FR (BA) | Check FR updates (Reviewer) |
|---|---|---|---|---|---|---|
| Jun 18, 2026 | Dev (Quoc) | HomePage | -Search Vehicles + mockup có sorting nhưng Spec ko đề cập |  |  |  |
| Jun 18, 2026 | Dev (Quoc) | Authentication | -  ATH-4.2: Spec không yêu cầu uppercase, mockup có. Spec yêu cầu number and special, mockup chỉ 1 trong 2 |  |  |  |
| Jun 18, 2026 | Dev (Quoc) | Profile Management |  |  |  |  |
| Jun 18, 2026 | Dev (Quoc) | Account Management |  |  |  |  |
| Jun 19, 2026 | Dev (Quoc) | Become a Host | + back lại step 1 xóa VIN(hoặc đổi VIN |  |  |  |
| Jun 19, 2026 | QC (Hoai) | Search Vehicles | 1/ Single result / extreme price: One card renders without layout break; price formatted with locale separators (e.g. $1,000,000 / day) 2/ Card for just-delisted vehicle clicked Detail Page shows an "unavailable/removed" state (not raw 404); path back to results 3/ need to have "home", "end" at the pagination |  |  |  |
| Jun 19, 2026 | QC (Hoai) | Vehicle View | A. Listing Header & Gallery (LTV-1) Single photo — arrows should disable; counter reads "1/1". MED Zero photos — no vehicle-image fallback is defined (only the host avatar has one). HIGH Rapid arrow spam / wrap at first–last — wrap-around or hard stop? Undefined. LOW Long vehicle title / missing tag value (e.g. petrol car has no Battery Range). LOW B. Host Summary Card (LTV-2) Brand-new host: 0 listings / 0 years — does it render "0 listings • 0 Years of Hosting"? MED Public Visitor clicks "Contact Host" — privacy message shows, but confirm the button even appears pre-login and no contact leaks. MED Host views their own listing — does the booking card / "Continue to Book" show for a Host actor? LOW C. Features Matrix (LTV-3) A feature group with no features — a blank badge is hidden (defined), but is the empty group header (Safety / Device Connectivity) also hidden? LOW +new "See All Features" with a very large list — overlay scroll/performance. LOW D. Policies (LTV-4) — entirely uncovered Host configured no custom rules — is the Host Custom Rules block hidden, or shown empty? MED +new Cancellation policy / threshold missing or host-overridden — the "24 hours" example is hardcoded; what if a host sets a different window or none? MED +new Petrol vs EV fuel policy text — the example is EV ("same charge level"); does a petrol car show different copy, or the EV text incorrectly? LOW +new Very long / many custom rules overflow — layout behaviour undefined. LOW +new E. Sticky Booking Card — dates & pricing (LTV-5.1–5.4) End date empty (carried from an open-ended search) — pricing/Selected-Days state + Continue-to-Book gating undefined. HIGH Same-day, End time before Start time — is the check enforced at time granularity? HIGH Past Start/End on a stale tab — only "End after Start" is validated; nothing blocks a past date. HIGH Sub-day / zero-duration trip — "Selected Days" proration undefined. HIGH Rapid edits → recalc + Stripe Tax call storm — no debounce defined. |  | Còn LTV-4 |  |
| Date | Quoc Nguyen Tran Anh | Renter Trip Management | - Tab names: Spec vs Mockup khác nhau - Search Bar (1.1) có trong spec nhưng KHÔNG có trong mockup - Status badge (2.1) — thiếu danh sách status values + color mapping - After the CHECK_OUT submit is complete, what happens next? There is no COMPLETED/CLOSED phase. - TRM-3.5 :"user manually initiates an early vehicle return" nhưng phase ONGOING không có nút nào cho phép điều này. |  |  |  |
| Date | Quoc Nguyen Tran Anh | Host Listing Management |  |  |  |  |
| Date | Quoc Nguyen Tran Anh | Host Booking Management |  |  |  |  |
| Date |  |  |  |  |  |  |
| Date |  |  |  |  |  |  |
| Date |  |  |  |  |  |  |
| Date |  |  |  |  |  |  |
| Date |  |  |  |  |  |  |

# FDD for client

## Sitemap

## Sitemap

Functional List Table

| Feature | Sub Feature | Description |
|---|---|---|
| Authentication | Login | User logs into the platform using Phone Number and Password. |
| Authentication | Sign Up | User registers an account using Phone Number, Password, and OTP verification. |
| Authentication | Forget Password | User could reset password via Phone number OTP |
| Authentication | Identity Verification | User verifies identity using Driving License and Email. |
| Main Page | Search Bar | Main navigation search bar allowing users to quickly search vehicles and locations. |
| Main Page | Listing Sections by Location | Homepage displays vehicle listings categorized by locations. |
| Search & Discovery | Search & Filter | Users can search vehicles using filters including Price, Vehicle Type, Make & Model, Fuel Type, Year, and Seats. |
| Search & Discovery | Listing Results | Search results display available vehicle cards matching search criteria. |
| Listing Page | Photos | Vehicle listing displays exterior and interior vehicle photos. |
| Listing Page | Vehicle Information | Vehicle details include Name, Seats, Fuel Type, Make, Model, Trim, Year, Category, Color, Doors, Transmission, Drive Configuration, Range, and Odometer. |
| Listing Page | Host Information | Displays host name, months on ACShare, number of bookings, or the number of listings. |
| Listing Page | Vehicle Features | Displays all vehicle features and specifications. |
| Listing Page | Vehicle Policy | Displays rental policies, platform rules, and custom trip rules. |
| Listing Page | Booking Form | Booking form captures Date and Pick-up Location for reservation. |
| Listing Page | Contact Information | Displays Host Phone Number and Email. |
| Host Page | Host Information | Displays host profile including Host Name, Introduction, Host Statistics, and Host Listings. |
| Booking & Checkout | Contact Information | Renter Provide Phone number + Email |
| Booking & Checkout | Driver Information | Renter provides Driver Name shown on Driving License. |
| Booking & Checkout | Payment Method | User enters Card Number, Expiration Date, Security Code, and Country for payment. |
| Booking & Checkout | Booking Information | Displays selected Vehicle, Rental Date, Pick-up Location, and Total Cost. |
| Account Management | Profile | User profile stores Email, Phone Number, Driver License, Languages, and Introduction. |
| Account Management | Account Settings | User manages account information and preferences. |
| Account Management | Payment Methods | User manages saved payment methods. |
| Account Management | Notifications | User receives booking, payment, and trip notifications. |
|  | Tax & Payout Information | Hosts configure payout receiving method and stores Personal/Business Tax Code, Legal Name, and Billing Address. |
| Trip Management (Renter) | Trip Page | Centralized page showing all renter trips. |
| Trip Management (Renter) | Trip Cards | Displays list of trips with booking summary and status. |
| Trip Management (Renter) | Trip Status | Trip lifecycle statuses include Pending, Check-in, On-going, Check-out, and Finished. |
| Trip Management (Renter) | Trip Summary | Displays complete booking and trip details. |
| Trip Management (Renter) | Contact Host | User can contact host directly regarding trip details. |
| Trip Management (Renter) | Cancel Booking | Renter can cancel booking before trip starts. |
| Trip Management (Renter) | Upload Check-in Photos | User uploads vehicle photos during check-in process. |
| Trip Management (Renter) | Mileage at Check-in | User records vehicle mileage during check-in. |
| Trip Management (Renter) | Emergency Assistance | Provides emergency support during active trips. |
| Trip Management (Renter) | Check-in Information | Displays trip start instructions and vehicle handover details. |
| Trip Management (Renter) | Upload Check-out Photos | User uploads vehicle condition photos during check-out. |
| Trip Management (Renter) | Report Issues | User can report damages or trip-related issues. |
| Trip Management (Renter) | Rebook Vehicle | User can quickly rebook previously rented vehicle. |
| Trip Management (Renter) | Check-out Information | Displays return instructions and trip completion details. |
| Booking Management (Host) | Booking Dashboard | Host dashboard displays all booking requests and statuses. |
| Booking Management (Host) | Booking List | Displays list of bookings managed by host. |
| Booking Management (Host) | Booking Status | Booking statuses include Pending, Check-in, On-going, Check-out, Finished, and Rejected/Cancelled. |
| Booking Management (Host) | Renter Information | Displays renter verification and booking details. |
| Booking Management (Host) | Vehicle Features & Policies | Host can manage vehicle features and booking policies. |
| Booking Management (Host) | Accept / Reject Booking | Host approves or rejects incoming booking requests. |
| Booking Management (Host) | Request Verification | Host requests renter identity verification before approval. |
| Booking Management (Host) | Cancel Booking | Host can cancel confirmed bookings. |
| Booking Management (Host) | Report Issues | Host reports renter or trip-related problems. |
| Become a Host | Verify | Host onboarding verification process.  + Phone number + Email + Profile Photo + Driver's License |
| Become a Host | First Listing Upload | First-time host onboarding flow that guides hosts through creating a complete vehicle listing.The process includes entering VIN & Plate Details (Make, Model, Trim, Year, Category, Color, Seats, Doors, Transmission, Drive Configuration, Fuel Type, Range, Odometer) Documents (VIN, Proof of Insurance) Photos Description (Vehicle Title, Vehicle Description) Features Locations Pricing (Daily Rental Rate, Trip Discounts) Availability (Advance Notice, Calendar) Rules (Platform Standard Rules, Custom Trip Rules) Review Save Draft |
| Listing | Upload Listing | Host uploads vehicle listing details and media. |
| Listing | Listing Cards | Displays all host vehicle listings. Active Listings: Displays currently active rental listings. (Quick Toggle Availability, Edit Listing Details) Pending Listings: Displays listings pending review or approval. Draft Listings: Displays unpublished draft listings. |
| Listing | Vehicle Performance Analytics | Analytics dashboard showing listing performance and booking trends. Impressions Metric Views Metric Book Metric Chart Filters |
| Financial Management | Earnings Dashboard | Dashboard displaying host financial performance and earnings overview. The dashboard would contain: Date Range Filter: Allows filtering reports and analytics by custom date ranges. Core Metrics: Displays Net Earnings, Commission Fees, Pending Balance, Net Revenue, and Projected Revenue. Monthly Performance Chart: Visual chart showing booking and revenue performance over time. Top Vehicle Breakdown: Displays highest-performing vehicle listings. |
| Financial Management | Transaction Details | Displays detailed payout and transaction records. Chart Filters: Allows filtering analytics data. Revenue Breakdown: Revenue components include Base Rental Earnings and Incident Reimbursements. Payout Status: Displays payout processing and completion status. Export Report: Hosts can export financial and performance reports. |
| Help Center & Support | FAQ | Frequently asked questions for renters and hosts. |
| Help Center & Support | Terms & Policies | Includes Platform Terms of Service, Privacy Policy, Guest Policies, and Host Policies. |
| Help Center & Support | 24/7 Assistance | Provides platform contact channels with around-the-clock customer support service. |
| Help Center & Support | Report Issue | Users can submit support tickets and issue reports. |

###AI Review Instruction

This document is considered business-aligned and implementation-ready unless a critical contradiction, missing core workflow, or major business risk is identified.

Review conservatively.
Do not generate assumptions, future enhancements, unnecessary edge cases, or theoretical improvements. Respect MVP Scope. No Hallucinated Requirements. Avoid Generic AI Feedback.

Only raise feedback if the issue:

blocks implementation,

creates major business risk,

breaks user workflow,

or causes logical inconsistency.

If the requirement is reasonable but incomplete, assume business intent is acceptable and mark as “Clarification Needed” instead of rejecting or expanding scope.

Do not treat optional improvements as defects.

# ✅ Overview

Functional Requirements Specification (FRS)

Project: RideArc - Arcshare

# Revision Table

| Version | Date | Description of Changes | Author | Reviewer | Approver |
|---|---|---|---|---|---|
| 1.0 | July 17, 2026 | Initial Draft Release | Dat Nguyen Quoc | Team QC | Canh Pham |

# Table of contents

Homepage

Search Vehicles

Vehicle View

Host View

Request Booking

Authentication

Profile Management

Account Management

Renter Trip Management

Trip Details

Renter Cancellation

Host Onboarding

Upload Listing

Host Listing Management

Host Booking Management

Host Cancellation

Host Financial Management

Notification

Report Issue

View Report

Help Center

# ✅ Authentication

# Software Requirements Specification: Authentication

## FR-ACS-ATH-1: Sign In

The system presents authentication and registration entry options.

FR-ACS-ATH-1.1: The system shall display the Sign In screen titled "Welcome to ArcShare".

FR-ACS-ATH-1.2: The user authenticates using their registered phone number and password.

FR-ACS-ATH-1.2.1: The screen shall render a Phone Number input field with a country code selector (default: +1) and a Password input field with a show/hide toggle.

FR-ACS-ATH-1.2.2: A "Forgot Password?" link shall be displayed inline, right-aligned to the Password field. ○ FR-2.2.3: A Login button shall be displayed below the input fields.

FR-ACS-ATH-1.2.4: Clicking Login shall trigger credential validation against the system.

FR-ACS-ATH-1.2.4.1 (Active Account): If credentials are valid and the account status is Active, the system shall authenticate the user and navigate them to the app's home screen

FR-ACS-ATH-1.2.4.2 (Soft Deleted Account / Pending Deletion): If credentials are valid but the account status is Pending Deletion (within the retention window), the system shall suspend the login process and display a Reactivation Modal: "Your account is scheduled for deletion on [Date]. Would you like to cancel the deletion and reactivate your account?"

Action - Reactivate: If the user selects "Reactivate", the system shall change the account status back to Active, halt the deletion countdown, authenticate the user, and navigate to the app's home screen.

Action - Cancel/Dismiss: If the user selects "Cancel" or dismisses the prompt, the system shall terminate the login attempt, keep the user logged out, and remain on the Sign In screen.

FR-ACS-ATH-1.2.4.3 (Hard Deleted Account): If the account has passed the retention window and has been permanently deleted, the system shall treat the phone number as unregistered and display an inline error: "Account does not exist."

FR-ACS-ATH-1.2.4.4 (Invalid Credentials): If the phone number and password combination is invalid (wrong password or unregistered phone number), the system shall display an inline error below the input fields: "Invalid phone number or password. Please try again."

FR-ACS-ATH-1.2.4.5 (Account Lockout): If the user enters wrong credentials many times → Account temporarily locked after repeated failed login attempts (5 times) → System should enforce a lockout policy and display an appropriate message: "Your account has been temporarily locked due to multiple unsuccessful sign-in attempts. Please reset your password to regain access."

FR-ACS-ATH-1.2.4.6: The form shall remain editable after a failed attempt so the user may correct and retry

FR-ACS-ATH-1.3: The screen shall display a supporting link at the bottom: "Don’t have an account? Sign Up" — clicking "Sign Up" shall navigate the user to the Create Account screen.

FR-ACS-ATH-1.4: Login session

User reopens the app → no need to log in again

User logs out → must log in again when reopening the app

The user opens the app on a new device → The system must notify “Your login has expired, or you are logged in on a different device.” -> must log in & force log out from old device

User clear cached data → must log in again ○ Deactivated account by Admin => force log out

## FR-ACS-ATH-2: Create Account

FR-ACS-ATH-2.1 Tapping "Sign Up" from the Sign In screen shall navigate the user to the "Create your account" screen.

FR-ACS-ATH-2.2: The screen shall display a Phone Number input field as the default input, containing:

A country code selector (e.g., 🇺🇸 +1) on the left

Placeholder text: 000-000-0000

FR-ACS-ATH-2.3: A "Send OTP" button shall be displayed below the input field.

FR-ACS-ATH-2.4: Upon entering a valid phone number and tapping "Send OTP", the system shall send a 6-digit OTP to the provided number and navigate the user to the OTP Verification screen.

Phone Number Validation & OTP Dispatch: Upon entering a valid phone number and tapping "Send OTP", the backend shall execute the following pre-checks:

Uniqueness Check (Existing Mobile): The system shall verify if the phone number is already registered. If true, the system shall block the OTP request and display an inline error message: "This phone number is already registered. Please sign in."

Spam Prevention (Rate Limiting): The system shall enforce a strict 60-second cooldown between initial "Send OTP" requests. If triggered too rapidly, it shall display: "Please wait 60 seconds before requesting a new code."

Success State: If the number is unique and within rate limits, the system shall send the 6-digit OTP and navigate the user to the OTP Verification screen. (Note: OTP Resend spam is further protected by the 5-attempt limit defined in FR-ACS-ATH-3.6)

## FR-ACS-ATH-3: OTP Verification

The system verifies the user's phone number ownership via a one-time passcode.

FR-ACS-ATH-3.1: The system shall display the "Verify Your Phone Number" screen with the message: "We will send a verification code to your phone number”.

FR-ACS-ATH-3.2: The screen shall render 6 individual digit input boxes that auto-advance focus upon each digit entry.

FR-ACS-ATH-3.3: An on-screen numeric keypad shall be displayed for digit input.

FR-ACS-ATH-3.4: A resend countdown timer shall be displayed (e.g., "Please wait XX seconds to resend").

FR-ACS-ATH-3.5: The "Resend Code" option shall be inactive during the countdown and activate only after the timer reaches 00:00.

FR-ACS-ATH-3.6: The system shall enforce the following limits:

Maximum OTP resend attempts: 5 times. After the 5th resend, the Resend option shall be disabled for a cooldown period of 5 minutes. Display error message “You have exceeded the allowed number of resend attempts. Please try again in 5 minutes.”

Maximum incorrect OTP entry attempts: 5 times. After the 5th incorrect entry, further input shall be blocked for a cooldown period of 5 minutes. Display error message “You have exceeded the allowed number of code entries. Please try again in 5 minutes.”

The user enters an expired OTP (timer ran out [5 minutes]) → Error message displayed: "Your code has expired. Please request a new one." —> "Resend Code" option becomes active

The user does not receive the OTP → Users can tap "Resend Code" after the timer expires, but within the resend limit.

The user enters an incorrect OTP → Error message shown on the OTP screen “Invalid verification code. Please try again.”; remaining attempts may be indicated

FR-ACS-ATH-3.7: Upon successful OTP verification, the system shall navigate the user to the Create Password screen.

## FR-ACS-ATH-4: Create Password

The user sets a secure password to protect their new account.

FR-ACS-ATH-4.1: The system shall display the "Create a password" screen with two input fields:

Password — with show/hide toggle

Confirm Password — with show/hide toggle

FR-ACS-ATH-4.2: The system shall display a Security Requirements checklist that validates in real time as the user types:

At least 8 characters

At least 1 number

At least 1 special character

FR-ACS-ATH-4.3: Each checklist item shall be marked green (✅) when met and red/grey (⬜) when unmet.

FR-ACS-ATH-4.4: The "Confirm →" CTA button shall remain disabled until:

All mandatory security requirements are met

The Password and Confirm Password fields match

FR-ACS-ATH-4.5: Upon tapping "Confirm", the system shall save the password and navigate the user to the Registration Successful screen

## FR-ACS-ATH-5: Registration Successful Screen

The system confirms the account has been created successfully.

FR-ACS-ATH-5.1: The system shall instantly render a dedicated "Success" confirmation viewport.

FR-ACS-ATH-5.2: The screen shall display the confirmation message: "Registration Successful! Your mobile number is verified. Get ready to experience ArcShare."

FR-ACS-ATH-5.3: The system shall automatically navigate the user to the Login Screen after a brief display duration (5 seconds), without requiring a manual tap.

FR-ACS-ATH-5.4: The system shall display the button “Sign In Now” to navigate the user to the Login Screen.

## FR-ACS-ATH-6: Forgot Password

The user initiates the password reset flow by providing their registered contact.

FR-ACS-ATH-6.1: Tapping "Forgot Password?" shall navigate the user to the Reset Password screen.

FR-ACS-ATH-6.2: The screen shall display the title "Forgot Password?" with the instructional text: "Don't worry, it happens. Please enter the phone number associated with your account."

FR-ACS-ATH-6.3: The screen shall display a Phone Number input field (with country code selector) as the primary input.

FR-ACS-ATH-6.4: A Send Reset Code button shall be displayed below the input fields.

FR-ACS-ATH-6.5: Tapping Send Reset Code shall trigger input validation before dispatching the OTP.

FR-ACS-ATH-6.6: If the phone number format is invalid, the system shall display an inline error: "Invalid phone number. Please check and try again."

Unregistered Number: If the phone number is valid but not registered in the system, the backend shall block the OTP dispatch and display an inline error: "Account not found. Please check your number or sign up.”

FR-ACS-ATH-6.7: Upon successful validation, the system shall send a 6-digit OTP to the provided contact and navigate the user to the OTP Verification screen.

FR-ACS-ATH-6.8: Upon successful OTP verification, the system shall navigate the user to the Create Password screen.

FR-ACS-ATH-6.9: Upon tapping "Confirm" the new password,, the system shall save the password and navigate the user to the Password Update Successful screen.

# Summary Table

| Element | Requirement | Error/Fallback Trigger |
|---|---|---|
| Sign In & Account States | Authenticates users via Phone Number and Password. Handles accounts in Active or Pending Deletion states | Invalid / Lockout: 5 failed attempts temporarily locks the account. Pending Deletion: Suspends login to show a Reactivation Modal. Hard Deleted: Blocks login and displays "Account does not exist" |
| Session Management | Maintains active sessions automatically when the app is reopened | Cross-Device / Admin: Logging into a new device, clearing cache, or Admin deactivation instantly invalidates the previous session and forces a log out |
| Create Account (Send OTP) | Dispatches a 6-digit OTP to unique, unregistered phone numbers. Enforces a 60-second cooldown between requests | Duplicate Number: Blocks OTP dispatch and displays "This phone number is already registered".<br>Rate Limiting: Displays a 60-second wait warning if triggered too rapidly |
| OTP Verification | Verifies the 6-digit code to confirm phone ownership, utilizing a resend countdown timer | Cooldown Lockout: 5 incorrect entries OR 5 resend requests strictly block further actions for 5 minutes. Expired Code: Prompts "Verification code expired" and activates the resend button |
| Create Password | Enforces a real-time security checklist (≥8 characters, ≥1 number, ≥1 special character) | The "Confirm" CTA button remains strictly disabled until all security requirements are checked green and both password fields match perfectly |
| Forgot Password | Validates that the inputted phone number is format-correct and actively registered in the system before sending a reset OTP | Unregistered Number: Blocks OTP dispatch and displays "Account not found. Please check your number or sign up.". |

# ✅ Homepage

# Software Requirements Specification: Homepage

The ACShare Homepage is the primary web landing page for unauthenticated visitors, registered users, and cross-platform users redirected from the parent Rider/Driver application (RideArc). It serves as the central hub for marketplace exploration, vehicle searches, and user onboarding.

| Attribute | Details |
|---|---|
| Actor | Public Visitor, Renter, Host |
| Trigger | The system shall render Homepage interface when the user triggers one of two entry paths: When the user navigates to the core platform domain url. When the user initializes from the native mobile application. |

## FR-ACS-HOM-1. Header Navigation Section

The header is a persistent utility bar fixed to the top of the viewport providing branding, access states, and global navigation.

FR-ACS-HOM-1.1 Brand Logo:

The system shall display the "ArcShare" brand logo on the far left.

Tapping or clicking the logo shall refresh the homepage view.

FR-ACS-HOM-1.2 Unauthenticated State (Default):

When no active session or cross-platform authentication token is detected, the system shall display a "Log in" button on the far right.

FR-ACS-HOM-1.3 Authenticated State (Cross-Platform Redirect):

If a user is redirected from the parent application (RideArc) with a valid authentication token, the "Log in" and "Sign up" buttons shall be hidden.

The system shall instead render a Notification Bell icon and the user's Profile Avatar in a circular frame on the far right.

FR-ACS-HOM-1.4 Interactive Behavior:

Clicking "Sign in" opens the Sign In interface.

Clicking "Sign up" opens the Account Creation interface.

Clicking the Profile Avatar (when authenticated) navigates the user to their Account/Profile Settings Dashboard.

## FR-ACS-HOM-2: Search Panel

A centralized search interface positioned over an ambient background image to capture user rental criteria.

FR-ACS-HOM-2.1 Location Input ("Where"):

The system shall display a location pin icon and an input text field with the placeholder "Where".

Upon focus, it shall accept alphanumeric characters to search for rental cities or pickup regions.

Autocomplete Rule: As the user types, the system shall suggest geographic locations matches. If the autocomplete service fails, the system shall allow raw text search submission.

FR-ACS-HOM-2.2 Start Date & Time Picker:

The system shall display a calendar icon and a combined selector field for "Start Date | Time".

Clicking the field shall launch an interactive date-time overlay picker.

FR-ACS-HOM-2.3 End Date & Time Picker:

The system shall display a calendar icon and a combined selector field for "End Date | Time".

Clicking the field shall launch an interactive date-time overlay picker.

Validation Rule: The selected End Date/Time must occur chronologically after the Start Date/Time. If the user selects an invalid date range, the system shall highlight the input boxes with a red warning state.

FR-ACS-HOM-2.4 Search Execution:

A "Search" button featuring a magnifying glass icon shall be displayed on the right edge of the card panel.

Clicking "Search" validates the parameters and navigates the user to the Search Results Screen.

## FR-ACS-HOM-3: Vehicle Showcase

A global vehicle showcase panel positioned below the search area for exploring all vehicles on the platform.

FR-ACS-HOM-3.1 Global Section Title & Page Indicators:

The system shall display a section title header "All Vehicles".

To the right of the section title, a pair of circular Left and Right pagination navigation buttons shall be provided.

The system shall track the horizontal view status and explicitly display a clear, text-based pagination count indicator text layout next to the navigation controls showing the active page status relative to total allocations (e.g., "1 of 60 pages").

FR-ACS-HOM-3.2 Showcase Listing Cards:

Each vehicle card within the showcase represents a distinct available vehicle and must display:

An image container rendering a high-resolution photo of the specific vehicle asset.

The exact Vehicle Title.

A combined text subtext string tracking manufacturing year and passenger seats count (e.g., 2024 • 5 Seats).

Pricing text showing the base rate per day (e.g., $75 / day).

Loading State: During initial data retrieval or network delays, the system shall display localized skeleton image containers as placeholders until the vehicle assets fully load.

FR-ACS-HOM-3.3 Navigation and Interaction:

Clicking the Right navigation button advances the layout array to the next sequence group and dynamically ticks the page text counter layout structure upwards.

Clicking the Left navigation button returns to the previous sequence group and decreases the indicator tracking integer down.

The system shall natively freeze and grey out the Left control button when displaying page 1, and freeze the Right control button when reaching the maximum cumulative pool page limit.

Clicking any vehicle model card navigates the user directly to its specific Vehicle Detail Page.

## FR-ACS-HOM-4: Global Footer Section

A structural component at the bottom of the page containing corporate structure references, platform directories, and legal information.

FR-ACS-HOM-4.1 Corporate Branding:

The footer shall feature the "ACShare" brand identifier alongside a dynamic copyright notice (e.g., © 2026 ACShare. All rights reserved.).

FR-ACS-HOM-4.2 Navigation Pillars:

The system shall layout organized columns of hyperlink nodes categorized by business intent:

Marketplace: Browse Cars, Electric Vehicles, Luxury Fleet.

Hosting: List Your Car, Hosting Rules, Insurance & Protection.

Company: About, Careers, Support.

Legal: Privacy Policy, Terms of Service.

FR-ACS-HOM-4.3 Behavior:

Clicking any hyperlink immediately routes the browser viewport context to its designated destination page

# Summary Table:

| Element | Requirement | Error / Fallback Trigger |
|---|---|---|
| User Profile Picture | Display user profile image if cross-platform token is resolved. | If missing or file missing → show default fallback avatar icon. |
| Search Autocomplete | Suggest geographic locations matches when typing in "Where" box. | If autocomplete service fails → allow raw text search submission on button click. |
| Date / Time Validation | Ensure "End Date/Time" occurs chronologically after "Start Date/Time". | If the user picks an impossible date range, it highlights the boxes with a red warning. |
| Dynamic Carousels | Pull initial regional inventories based on active query feeds. | If network service delays → render localized skeleton image containers placeholder blocks. |
| Platform Redirection | Automatically logs the user in if they jump over directly from the Rider/Driver app. | If the login link fails to read, it safely treats them like a normal anonymous website visitor. |

# ✅ Search Vehicles

# Software Requirements Specification: Search Vehicles

The Search Vehicles feature allows users to input their desired location and rental dates from the homepage to instantly view available vehicles, while providing an advanced search results page where they can dynamically edit their criteria and apply granular feature filters (such as vehicle type, seating, and model year) to find their perfect ride.

## FR-ACS-SCH-1: Homepage Search & Redirection

FR-ACS-SCH-1.1 Search Bar:

Upon loading the Homepage, the system shall automatically pre-populate the search date parameters to provide a default booking window for the user. The location input field ("Where") shall remain empty with the default placeholder "Where" to encourage user input.

FR-ACS-SCH-1.2 “Where” Search Bar:

Clicking the “Where” field expands a dropdown menu allowing them to click a shortcut entry (such as "Current location") or manually type to click a filtered destination address. Location Fallback Rule: If the Where input field is left empty upon clicking "Search", the system shall automatically assign a fallback choice of "Anywhere" to indicate an unrestricted global vehicle search

FR-ACS-SCH-1.2.1 Location Permission Denied: If a user clicks the "Current location" shortcut but browser/OS permissions are denied, the system intercepts the fallback and displays an error toast: "Location access denied. Please enter a city or address manually."

FR-ACS-SCH-1.3 “Date” Search Bar:

Upon initialization, the Start Date | Time and End Date | Time fields shall be strictly mandatory and auto-populated. The system shall set the Start Date to the next available one-hour time block based on the current system time, and the End Date to exactly 3 calendar days later.

Non-clearable Constraint: The system shall not provide a clear or delete function (e.g., no "X" icon or backspace clearing) for these date parameters. Users are strictly prohibited from leaving these fields empty; they may only modify the duration by selecting new values from the interactive calendar overlay.

All historical dates and times preceding the active server clock shall be disabled and rendered non-interactive to completely block past-date reservation searches

FR-ACS-SCH-1.4 Destination Redirection:

The system shall take the active choices and automatically move the user over to the dedicated Search Results Page (/search) to view the appropriate vehicle listings.

## FR-ACS-SCH-2: Search Results

FR-ACS-SCH-2.1 Editable "Where" Search Bar:

The Search Results screen shall render an inline text input box pre-populated with the location if the user filled it on the homepage. If the user did not fill it, the field shall display the "Anywhere" placeholder state.

Clicking into this input field shall trigger a real-time autocomplete suggestion list sorting exact matches first.

FR-ACS-SCH-2.2 Interactive Date-Time Overlays:

The layout shall present interactive selector blocks representing active trip durations.

Clicking into the From or Until parameters segments shall trigger a localized overlay sheet or interactive context dropdown component relative to the targeted field.

The system shall map interactive down-caret indicators next to the date and time strings to visually communicate to users that clicking the area expands selection trays natively.

FR-ACS-SCH-2.3 "Update Search" Action Trigger:

A high-visibility action icon or button shall reside on the far right edge of the location-date matrix.

Triggering this action executes an asynchronous background retrieval call to update inventory listings based entirely on the modified dataset parameters.

FR-ACS-SCH-2.4 Sorting Control

The system shall display a "Sort by:" dropdown control aligned to the right side, directly above the vehicle grid results.

The sorting options shall include: Relevance (Default), Price: Low to High, and Price: High to Low.

Changing the sort option shall trigger an asynchronous background request to reorder the displayed vehicle cards based on the selected criteria, without resetting the active search parameters or applied filters.

## FR-ACS-SCH-3: Advanced Vehicle Feature Filters

A dedicated interaction interface component allowing deep multi-attribute drilling of available rental units.

FR-ACS-SCH-3.1 Filter Categories Layout:

The system shall surface structured filter options categorized distinctly by asset metadata properties:

Price Range: A dropdown allowing users to define minimum and maximum daily rental rates.

Vehicle Type: Multi-select options mapped to fleet tiers and body styles (e.g., Sedan, SUV, Luxury).

Seats: Selection boxes filtered by passenger accommodation volume indicators (e.g., 4 Seats, 5 Seats, 7+ Seats).

Fuel Type: Multi-select options mapped to the vehicle's powertrain (e.g., Electric, Hybrid, Gasoline).

Make & Model: A nested dropdown allowing users to filter by specific automotive manufacturer brands and their corresponding vehicle models.

FR-ACS-SCH-3.2 Interaction & Instant Query Update Behavior:

Clicking any filter category option shall instantly toggle its active selection state, highlighting the item with a distinct primary brand outline frame or checkmark check status.

The main display panel grid showing vehicle entries shall instantly transition into a temporary loading skeleton structure, running background data mutations to filter down the matched inventory view.

FR-ACS-SCH-3.3 Filter Reset Control:

A quick text hyperlink button reading "Clear All" shall be pinned to the filter panel wrapper header area.

Clicking this control immediately deselects all active criteria checkboxes simultaneously, prompting a background update to revert listings back to the core global search status.

## FR-ACS-SCH-4: Global Inventory Grid Display Logic

This section defines how vehicle results are structured, handled, and rendered to the user, displaying the entire platform inventory.

FR-ACS-SCH-4.1 Default "Show All" State:

When the Search Results page loads, the system shall fetch and display all active vehicles within the entire marketplace fleet database by default.

Dynamic Count Header: Renders a typography header listing total available assets (e.g., "32 cars available").

Grid Presentation: Vehicles shall be rendered in a multi-column responsive layout grid consisting of standardized item cards displaying the asset image, vehicle title, model details, seating capacity, and daily pricing tier.

Extreme Pricing & Single Results: If exactly 1 vehicle returns, it renders standalone without breaking grid formatting.

Extreme pricing values must apply locale digit separators (e.g., "$1,000,000 / day") and wrap safely without overflowing card boundaries.

FR-ACS-SCH-4.2 Stale Route Interception (Just-Delisted Fallback)

Clicking a vehicle card deleted or hidden mid-session by a host shall intercept the missing data error (404 Exception) to block raw system crashes.

The redirected detail viewport shall display a polished unavailable placeholder reading exactly: "This vehicle is no longer available." and provide a button labeled "Back to Search Results".

FR-ACS-SCH-4.3 Pagination and Load Limits:

Page Limit: Enforces a strict pagination ceiling of exactly 12 vehicle cards per page.

Control Bar: If total listings exceed 12, a numeric bar anchors fixed at the bottom baseline of the grid using standard < (Previous) and > (Next) buttons.

7-Page Truncation Rule: For result sets exceeding 7 pages, the system suppresses middle indexes using ellipsis (...) tokens, rendering precisely as:
< 1 ... [Current-2] [Current-1] [Current] [Current+1] [Current+2] ... [Last] >
(e.g., on Page 30 out of 68: < 1 ... 28 29 [30] 31 32 ... 68 >).

Boundary Constraints:

Page 1 Edge State: do not display left ellipsis and preceding integers. The < button switches to a disabled, non-interactive state. (Layout: [<] [1] 2 3 ... 68 >).

Final Page Edge State: do not display right ellipsis and trailing integers. The > button switches to a disabled, non-interactive state. (Layout: < 1 ... 66 67 [68] [>]).

Clicking any valid, active navigation control smoothly resets the viewport scroll focus back to the top of the grid and mounts the next sequence of 12 vehicle records via a fresh database query.

FR-ACS-SCH-4.4 Empty Search State: which dictates that a zero-match query replaces the grid with an empty-state illustration and the message: "No cars match all selected filters. Try removing a feature to see results."

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Location Parameter (Where) | Accepts any typed city, neighborhood, or region name, or can be left completely blank. | If left empty, the system automatically sets it to "Anywhere" to show cars from all over the map. |
| Trip Dates | Start Date and End Date are strictly mandatory and auto-populated (Start: next available hour, End: exactly 3 days later). | The system does not allow clearing the dates. All historical dates and times preceding the active server clock are strictly disabled and non-interactive. |
| Pagination | Shows a maximum of exactly 12 car cards on the screen at one time to keep things clean. | If there are 12 cars or fewer in total, it completely hides the page selection numbers at the bottom. |
| Filter Mix Checks | Combined metadata filters must match against active operational database array rows. | If the combination results in zero cars, it shows a message: "No cars match all selected filters. Try removing a feature to see results." |
| Asynchronous API Timeout | Refreshes the car list quickly in the background whenever changes are made. | If the internet drops out completely while filtering, it displays an error screen with a manual "Retry" button. |
| Global Inventory Grid & Extreme Pricing | Displays all active vehicles by default. Extreme pricing values apply to locale digit separators (e.g., $1,000,000). | Stale Route Interception: If a vehicle is delisted mid-session, clicking it intercepts a 404 crash and displays "This vehicle is no longer available." |

# ✅ Vehicle View

# Software Requirements Specification: Vehicle View

The Vehicle Detail Page lets renters review comprehensive vehicle specifications, specific device features, operational rental policies, pricing breakdown line items, and host profiles before initiating a formal reservation request.

## FR-ACS-LTV-1. Listing Header

FR-ACS-LTV-1.1 Vehicle Images & Specification Header:

The system shall display high-resolution product imagery preview centered on the vehicle asset.

Circular Navigation: Left and right arrow overlay buttons positioned on the margins of the container shall allow manual horizontal sliding between photos.

When a user clicks the Next button while viewing the last image, the system shall display the first image.

When a user clicks the Previous button while viewing the first image, the system shall display the last image.

A persistent numeric asset counter badge (e.g., 1/10) shall be locked to the absolute bottom-right corner of the image space to track visible positions relative to total pool allocations.

Single Image Constraint: If the vehicle profile contains exactly 1 image file entry, both the left and right arrow navigation controls shall programmatically switch to a disabled, non-interactive visual state, and the numeric counter badge shall read exactly "1/1".

Zero Image Fallback State: If the vehicle record database query returns 0 images, the layout engine shall suppress rendering crashes and inject a standardized system illustration placeholder asset showing a clean vector car silhouette labeled exactly: "No image available".

FR-ACS-LTV-1.2 Asset Identity:

Directly below the imagery layer, a text header shall display the exact vehicle title. To prevent layout breaks on long names, text strings that exceed the horizontal width boundary shall wrap cleanly onto a second row, automatically shifting the lower metadata tag grid downward.

Beneath the title, the system shall display a horizontal row of tags:

Year

Powertrain Variant

Number of Seats

Max Battery/Fuel Range metrics

If an asset record is missing a value, the platform shall completely hide that specific token badge block, shifting adjacent tags leftward to prevent empty whitespace gaps.

## FR-ACS-LTV-2: Host Summary Card

FR-ACS-LTV-2.1 Host Information:

The system shall display the host's circular profile photo avatar on the left, full display name to the right, and a statistics metadata string reading exactly: [Total active listings] listings • [Host duration] (e.g., "12 listings • Hosting for 11 months")

If the host tenure is less than 12 months, the system shall display the tenure in months. (e,g, "Hosting for 11 months").

If the host tenure is 12 months or greater, the system shall display the tenure in years.

Dynamic "New Host" Rules: The tenure string tracking active duration on ArcShare shall execute conditional logic based on parameters managed via the Content Management System (CMS):

Zero-Baseline State: If a brand-new host registers a profile containing 0 historical listings and 0 active tenure months, the formatting block shall hide the zero-listing count and display exactly: "New Host".

Configurable Tenure Threshold: If a host has been registered for less than 3 months (or the CMS-configured threshold), the system shall display "New Host".

FR-ACS-LTV-2.2 Communication Action:

The "Contact Host" button shall be visible to all users.

Clicking the "Contact Host" button shall display an inline privacy text block reading: "Contact Information Locked: To ensure marketplace security, the Host's direct contact phone number will be shared with you automatically via Email and your Trip Profile immediately after your booking is confirmed."

FR-ACS-LTV-2.3 Communication Action:

Clicking the Host Photo profile shall route the browser to the public Host Profile View.

## FR-ACS-LTV-3: Vehicle Features Matrix

FR-ACS-LTV-3.1 Feature Matrix Grid & Suppression Rules

The system shall display vehicle features based on the active feature configuration defined in the CMS. Features shall be grouped under their corresponding category headings.

Host Custom Features Append: If custom host features exist, the system shall dynamically append a uniform group container directly below the CMS blocks, capped with the exact header: "Host Custom Features".

Empty Group & Section Suppression:

If a feature category contains no active features, the system shall not display that category or its heading.

If the vehicle has no available features, the entire Vehicle Features section shall be hidden.

FR-ACS-LTV-3.2 Extended Specifications Control

Each feature category shall display a maximum of 4 features on the Vehicle Detail Page.

If any category contains more than 4 features, the system shall display a single "See All Features" link at the bottom of the Vehicle Features section.

If no category exceeds the preview limit, the "See All Features" link shall not be displayed.

Clicking "See All Features" shall open a scrollable modal displaying the complete list of vehicle features. Features shall remain organized under their respective category headings.

Closing the modal shall return the user to the Vehicle Detail Page at their previous scroll position.

FR-ACS-LTV-3.3 Vehicle Media Load Failure

If vehicle images cannot be loaded due to a network or system error, the system shall display a placeholder image and the following message: "Failed to load vehicle media. Please refresh."

## FR-ACS-LTV-4: Operational Guidelines & Policies

FR-ACS-LTV-4.1 Rental Policies Framework:

FR-ACS-LTV-4.1.1: Rental Policies Section: This section renders the fixed platform-level operational policies applicable to the specific vehicle.

Cancellation Policy: The system shall display a calendar icon with the title "Free cancellation". The subtext shall dynamically reflect the cancellation window. By default, it displays: "Full refund if cancelled up to 24 hours before trip starts.". If the host modifies the default cancellation window, the parameter within the text string shall automatically update to reflect the active threshold.

Fuel & Charging Policy: The system shall display an icon with the title "Charging & Fuel". The descriptive text must dynamically evaluate the vehicle's "Fuel Type" metric to prevent policy inaccuracies and financial loopholes:

If Fuel Type is Electric/Hybrid: The system shall display exactly: "Return with the same charge level or pay for the missing charge plus a $25 service fee."

If Fuel Type is Gasoline: The system shall automatically adjust the text string to read exactly: "Return with the same fuel level or pay for the missing fuel plus a $25 service fee."

FR-ACS-LTV-4.1.2: Car Rules Section (Host Custom Rules): This section renders the specific rules selected or inputted by the host during the Listing Upload phase.

Rule Rendering: Each rule shall be displayed as a distinct row containing its respective icon and descriptive string (e.g., "Strictly no smoking. $250 cleaning fee will apply.", "No pets allowed unless in a carrier.").

Empty State Suppression: If the host has not configured any custom vehicle rules, the system shall completely hide the "Car Rules" block and its header from the viewport. It shall not render an empty layout shell.

Overflow Layout Rule: To prevent layout breaks on the detail page, if the host configures a list of rules that exceeds 3 items, the system shall display only the first 3 rules and append an interactive link labeled "See all rules". Clicking this link shall open a scrollable modal displaying the complete list of vehicle rules

## FR-ACS-LTV-5: Interactive Sticky Booking Card

A floating transaction card anchored firmly to the right side of the layout area to collect scheduling details and display real-time pricing line items.

FR-ACS-LTV-5.1 Booking Date and Time Matrix:

FR-ACS-LTV-5.1.1 Initialization The Trip Start and Trip End fields shall automatically pre-populate when the Vehicle Detail Page loads based on the following fallback priority:

Search Parameters: If the renter arrives from a Search Results page containing valid trip dates, the system shall populate Trip Start and Trip End using the selected search parameters.

Undefined Parameter Gating: If a renter lands on the detail page from an open-ended index query where the travel end date parameter field remains completely empty:

The line-item ledger matrix calculation loop shall be suppressed.

The cost panel breakdown rows shall display a placeholder text string reading: "Select dates to calculate pricing".

The primary "Continue to Book" action control button element shall change to a disabled, non-interactive state.

FR-ACS-LTV-5.1.2 Clicking the Trip Start or Trip End interactive input blocks shall launch an integrated calendar and time-picker overlay displaying explicit constraints:.

FR-ACS-LTV-5.1.2.1 The calendar shall display the following date statuses:

Available: Highlighted as selectable dates and hourly slots open for customer reservation booking.

Unavailable (Lock): Explicitly disabled, non-selectable visual treatments applied to specific dates and hourly time slots if:

The Host has manually blocked the date.

The vehicle is unavailable due to system scheduling restrictions.

The renter already has an active booking for the same vehicle that overlaps the selected date and time coordinates

Invalid Date & Time Selection

Dates and hourly slots occurring before the selected Trip Start coordinate shall be strictly disabled for Trip End selection.

Any time slot that falls within a blocked/booked window (Unavailable status) shall be unclickable, preventing the renter from completing a selection that causes a scheduling overlap.

FR-ACS-LTV-5.1.2.2 Trip Start Selection

When the renter selects a Trip Start date and time slot , the selected date shall be highlighted.

The system shall automatically enter Trip End selection mode.

FR-ACS-LTV-5.1.2.3 Trip End Selection

The renter may only select a date and time slot occurring chronologically after the selected Trip Start date and time.

As the renter selects an end date/time, the calendar shall visually highlight the entire date range between Trip Start and Trip End.

The Trip Start and Trip End dates shall be displayed using a distinct selected-state indicator.

FR-ACS-LTV-5.1.2.4 Invalid Date & Time Selection

Dates and hourly slots occurring before the selected Trip Start coordinate shall be strictly disabled for Trip End selection.

Unavailable date shall not be selectable.

FR-ACS-LTV-5.1.2.5 Availability Validation

Before confirming a date and time selection, the system shall execute a strict backend validation to ensure the selected date range does not overlap with any existing bookings.

The system shall also verify that the renter does not already have an overlapping booking for this same vehicle during the selected dates.

If a scheduling conflict occurs, the date range shall be rejected and the system shall display a validation message: "These dates are no longer available due to existing bookings or mandatory vehicle maintenance buffers."

FR-ACS-LTV-5.1.2.6 Upon successful date selection, the calendar shall close automatically and the Booking Card shall recalculate pricing immediately.

FR-ACS-LTV-5.1.2.7 Mandatory Turnaround Buffer: To ensure sufficient time for vehicle cleaning, post-trip inspection, and hand-off preparation, the system shall automatically append a mandatory 2-hour maintenance buffer immediately following the scheduled Trip End time of any confirmed booking. This 2-hour window shall be systemically hard-blocked in the vehicle's availability calendar. Any new search query or booking request that overlaps with either an active booking or its subsequent 2-hour turnaround buffer shall be rejected and marked as unavailable.

FR-ACS-LTV-5.2 Cost Display:

The Booking Card shall display the vehicle's daily rental rate in large, bold text at the top of the card.

A summary of the estimated trip cost shall be displayed next to the daily rental rate based on the currently selected trip dates.

FR-ACS-LTV-5.3 Pickup and Return

The system shall display a dropdown field for selecting the pickup and return location.

Selecting the dropdown shall display the list of available pickup and return locations configured by the Host.

FR-ACS-LTV-5.4 Line-Item Pricing Ledger Matrix:

Below the input blocks, a transparent cost breakdown panel itemizes formulas cleanly before confirming:

Base Trip fee: Displays base rental cost calculation (Daily Rate * Selected Days).

Discount: Displays the total discount amount applied from duration-based discounts

Platform service fee: Displays standard platform operational margins.

Pickup Fee: Displays the fixed location custom surcharge set up by the vehicle Host during their handover station setup.

Tax: Displays the tax amount fetched dynamically from the Stripe Tax API based on the pickup location option.

Total: Displays a large bold typography row reading exactly "Total" on the left margin, aligned directly with the calculated cumulative checkout charges total.

FR-ACS-LTV-5.4.1 Display a button labeled "Continue to Book" handles form submission and payment gateway authorization routing.

FR-ACS-LTV-5.4.2 Clicking the "Continue to Book" shall lock the vehicle's calendar availability for a strict duration of 15 minutes (time-bound is configured in the CMS) to prevent other users from booking the same vehicle while the renter completes the checkout flow.

FR-ACS-LTV-5.4.3 The system shall enforce conditional routing paths based on whether the actor is a guest visitor or a verified logged-in user:

Public Visitor: The system shall intercept the flow, open a modal login/registration overlay window, and securely hold the vehicle reservation in a temporary session cache. The 15-minute booking hold timer shall continue to count down in the background during the authentication process. Upon successful authentication, the system shall instantly evaluate vehicle availability.

Upon successful authentication, the system shall instantly evaluate vehicle availability per FR-ACS-LTV-5.7 before completing redirection directly to the checkout screen.

Session Abandonment Rule: The temporary session cache and vehicle hold are strictly governed by a server-side 15-minute expiration timer (Time-To-Live/TTL). If the user abandons the process (e.g., closes the browser tab, drops off, or fails to authenticate) the system shall automatically clear the temporary session cache and release the vehicle hold exactly when the 15-minute timer expires, ensuring the vehicle is returned to public availability.

Logged-In User: The system shall route them directly to the interactive checkout view with the 15-minute countdown clock actively running.

FR-ACS-LTV-5.5 Pricing Recalculate

FR-ACS-LTV-5.5.1 The system shall automatically recalculate all pricing components whenever the renter modifies any trip scheduling parameter.

Pricing recalculation triggers include:

Trip Start date changes.

Trip End date changes.

Pickup time changes.

Return time changes.

Pickup location changes.

FR-ACS-LTV-5.5.2 To prevent excessive pricing and tax calculation requests, the system shall wait 500 milliseconds after the user's last change to the booking date, time, or location before recalculating pricing and taxes.

Immediately upon any modification to the trip scheduling parameters, the system shall transition the "Continue to Book" action button to a disabled, non-interactive state and mask the Line-Item Pricing Ledger Matrix with a loading state (e.g., skeleton UI blocks).

Pricing and tax calculations shall only be performed after the 500-millisecond waiting period has elapsed.

The system shall only remove the loading state, display the updated values, and re-enable the "Continue to Book" button after successfully receiving complete responses from all pricing, tax, and external API recalculation requests.

FR-ACS-LTV-5.6 Post-Authentication Availability Validation

FR-ACS-LTV-5.6.1 Upon successful authentication of a Public Visitor, the system shall immediately execute an asynchronous background check to re-verify the vehicle’s calendar availability before rendering the Checkout screen.

If the vehicle was successfully booked by another user during the registration interval, the system shall intercept the routing flow, prevent access to the checkout screen, and display a persistent on-screen error modal stating: "This vehicle was booked by another user while you were logging in. Please select another vehicle."

FR-ACS-LTV-5.6.2 The error modal specified in FR-ACS-LTV-5.7.1 shall provide an action button labeled "Return to Homepage".

Clicking this button shall redirect the user back to the Homepage.

## FR-ACS-LTV-6: Similar Fleet Carousel Sheet

FR-ACS-LTV-6.1 Proximity Carousel Logic:

The system shall parse the active location token to render a horizontal car carousel slider block titled exactly: "Similar Vehicles in [City Name]".

To the far right edge of the section title, a pair of circular Left and Right horizontal navigation buttons handles manual sliding.

FR-ACS-LTV-6.2 Alternative Card Options:

The carousel displays up to 8 alternative active marketplace options.

Each vehicle summary card displays a car thumbnail container, model title, manufacturing year, seating capacity, and daily rental price text.

# Summary Table

| Element | Requirement | Error / Fallback Trigger |
|---|---|---|
| Host Profile Picture | Displays the host's personal profile photo next to their name. | If the photo is missing, it shows a standard blank avatar circle placeholder. |
| Vehicle Features List | Organizes verified feature badges (like safety or bluetooth) under neat group headings. | If a feature box is left blank, that specific badge is completely hidden from view. |
| Booking Panel | Automatically pre-populates Trip Start and Trip End based on the user's previous search parameters. | If no search data exists, it defaults Trip Start to the earliest available date at 10:00 AM, and Trip End to +3 days later. If End Date is somehow undefined, it disables the Booking button and displays "Select dates to calculate pricing". |
| Date Order Check | The calendar overlay strictly enforces chronological and availability chronology for selections. | Dates occurring before the selected Trip Start, or overlapping with existing bookings, are strictly disabled and unselectable on the calendar. |
| Similar Cars Section | Dates occurring before the selected Trip Start, or overlapping with existing bookings, are strictly disabled and unselectable on the calendar. | (N/A - Displays available vehicles up to the maximum limit of 8). |
| Page Loading Screen | Shows loading states (skeleton UI blocks) during background actions like pricing recalculations. | If vehicle media fails to load due to network error, it displays a placeholder image with the text: "Failed to load vehicle media. Please refresh." |

# ✅ Host View

# Software Requirements Specification: Host View

The Host Profile View feature allows users and prospective renters to display and explore a public, marketplace-facing summary of a host's history, public profile details, personal biography, and complete vehicle fleet directory. It functions as a transparent trust-building directory within the platform ecosystem, letting renters assess a host's marketplace tenure and operational scale before committing to booking funnels.

| Attribute | Details |
|---|---|
| Actor | Public Visitor, Renter, Host |
| Trigger | The system shall render Host View interface when the user triggers Clicking on the Host Profile picture, display name link, or structural metadata rows from any active Vehicle Detail listing page context panel. |

## FR-ACS-HSV-1. Public Profile Banner

FR-ACS-HSV-1.1 Host Public Profile Summary:

Avatar Container: The system shall display the Host's profile photo in a circular avatar. If the Host profile fails to load, the system shall display the system-defined default profile icon instead.

Host Information: The system shall display the following information:

Host display name.

Member since [Month YYYY] (e.g., Member since Oct 2021).

Host bio in a read-only text area.

A summary text in the following format: [Total Active Listings] listings • Hosting for [Duration]

Hosting Duration Rules:

If the Host has been registered for less than 12 months, the duration shall be displayed in months (e.g., Hosting for 11 months).

If the Host has been registered for 12 months or more, the duration shall be displayed in years (e.g., Hosting for 2 years).

FR-ACS-HSV-1.2 Host Profile Fallback

If an asynchronous database timeout occurs, the targeted host profile is flagged as deactivated, or the cloud asset repository link for the profile image fails to resolve:

The system shall display a default profile avatar.

The system shall replace the Host information with the message "Host information unavailable".

Empty or unavailable profile fields shall not be displayed.

## FR-ACS-HSV-2. Fleet Inventory

FR-ACS-HSV-2.1 Visualization Summary & Controls:

The system shall render a multi-column responsive layout grid section titled exactly: "Host's Vehicles ([Total Active Vehicle Count])".

FR-ACS-HSV-2.2 Listing Cards:

Each vehicle summary card within the showcase matrix represents a distinct, available vehicle unit matching the host's profile and must display:

An image container rendering a high-resolution photo of the specific vehicle asset.

An interactive favorite toggle icon overlay (heart silhouette) positioned on the upper-right corner of the image card space.

The exact vehicle year, make, and model name string (e.g., "Tesla Model 3").

A structural subtext string tracking baseline metric tag parameters: Seating capacity (e.g., "5 Seats"), Powertrain Classification (e.g., "ELECTRIC"), and Performance Package (e.g., "SELF-DRIVING").

Bold pricing accent text showing the base rental rate per day (e.g., "$189 / day").

FR-ACS-HSV-2.3 Navigation:

Clicking any part of a vehicle summary card container closes the host page immediately, and routes the browser focus directly to that car’s dedicated Vehicle Detail Page view layout.

## FR-ACS-HSV-3: Suggestions Fleet Expansion

FR-ACS-HSV-3.1 Initial Display & Limit:

The system shall display a maximum of 12 vehicle listing cards per page in a 4-column grid format based on the UI layout.

FR-ACS-HSV-3.2 Pagination Control:

If the host has more than 8 active vehicles, the system shall render a horizontal numeric pagination control bar anchored at the bottom of the fleet grid (e.g., < 1 2 ... 4 >).

Clicking any valid numeric page node or directional arrow (<, >) shall fetch and render the corresponding batch of vehicle listings, seamlessly scrolling the user's viewport back to the top of the "Host's Vehicles" section.

The directional arrows (<, >) shall be disabled (greyed out) when the user reaches the absolute first or final page boundary respectively.

# Summary Table:

| Element | Requirement | Error / Fallback Trigger |
|---|---|---|
| Avatar | Display host profile image if custom file is resolved. | If not available or asset path fails →show default fallback avatar icon. |
| Biography Text Area | Render custom description text paragraph copy up to a strict limit of 1000 characters. | If biography string is unconfigured →hide text container row block entirely. |
| Trust Badges Row | Display shortcut chips (Years, Listings, Trips) below biography copy if entries exist. | If specific metric values are not yet configured →card shows default prompt. |
| Fleet Matrix Grid | Enforce a strict pagination ceiling limit tracking active database listing rows. | If a vehicle entry is flagged under an unpublished draft state, an unapproved admin block, or a blackout date →completely hide row from visitor view. |
| Expansion Trigger Link | Allow dynamic list expansion through the centered "See more listings" control link button. | If the system finishes retrieving the absolute final index row of the host's fleet pool →programmatically hide and deactivate the control button link completely. |
| Loading State | Show animated skeleton UI cards placeholder blocks while fetching background data. | If loading query service fails or timeout triggers →show explicit on-screen data failure component with a manual "Retry" action button. |

# ✅ Request Booking

# Software Requirements Specification: Book Vehicle

The Book Vehicle feature allows renters to review their selected vehicle summary, verification status, and exact calculation data parameters before submitting a formal booking request. This module serves as a critical transaction validation layer that handles renter contact information, driver validation records, and credit card processing details to secure payment authorizations through automated systems before launching a trip.

| Attribute | Details |
|---|---|
| Actor | Public Visitor, Renter, Host |
| Trigger | The system shall render the Checkout interface when the Public Visitor/ Renter triggers: Clicking the “Continue to Book” in the Listing view. |

## FR-ACS-CKO-1: Screen Initialization

FR-ACS-CKO-1.1 Base Trip Validation

Before initializing the Booking Request screen, the system shall validate that the Base Trip Fee is greater than $0.00.

If the Base Trip Fee is less than or equal to $0.00:

The Booking Request screen shall not be displayed.

The system shall display the error message: "This vehicle is currently unavailable for booking. Please try another vehicle or contact Support."

If the Base Trip Fee is greater than $0.00, the system shall display and initialize the Booking Request screen normally.

FR-ACS-CKO-1.2 Hold Countdown

Upon entering the Booking Request screen, the system shall inherit the active 15-minute booking hold timer initiated from the Vehicle Details page (as defined in FR-ACS-LTV-5.5.2).

The system shall not restart or reset the timer. It must display the exact remaining time of the active session hold.

The system shall display a persistent information banner above the booking form: "Complete your booking within [MM:SS] to keep this vehicle reserved." The countdown timer shall update continuously in real time.

If the 15-minute global countdown expires while the user is completing the checkout form (or if it already expired during the login/registration phase before reaching this screen), the system shall automatically release the vehicle hold, invalidate the session, and display the message: "Your reservation has expired. Please restart your booking if the vehicle is still available." A primary action button labeled "Back to Vehicle Details" shall be displayed.

Cross-Tab Synchronization Constraint: The vehicle hold session and countdown timer shall be bound globally to the User ID and Vehicle ID. If the renter opens the Booking Request screen for the same vehicle in multiple browser tabs or windows, all instances shall strictly share and inherit the exact same active countdown timer. The system shall not generate parallel or duplicate holds for the same vehicle.

Session Persistence & Page Reload Constraint: The active booking hold session and its countdown timer must be persisted synchronously with the server based on the absolute expiration timestamp. If the renter reloads the page (e.g., F5), refreshes the browser, or accidentally closes and restores the active tab, the system shall retrieve the exact remaining time from the server. The timer shall continuously resume from the current remaining duration. The system shall strictly not reset the timer back to the default 15 minutes, nor shall it prematurely release the vehicle hold.

Network Interruption & Reconnection Constraint: If the user's device loses network connectivity during the active hold session, the client-side timer shall continue counting down locally based on the device clock. Upon network reconnection, the system shall immediately resynchronize with the server's absolute expiration timestamp.

If the hold is still valid upon reconnection, the timer shall automatically adjust to reflect the exact remaining server time (e.g., resuming accurately at the remaining duration minus the offline period).

If the 15-minute global countdown expires during the offline period, the system shall instantly trigger the expired booking hold flow, invalidate the session, and display the expiration message: "Your reservation has expired. Please restart your booking if the vehicle is still available."

FR-ACS-CKO-1.3  User Data Auto-Populate Upon & Validation: Upon initialization of the Booking Request screen, the system shall asynchronously query the active user database session to pre-populate the contact fields (Full Name, Phone Number, and Email Address).

Loading State & Fallback: The system shall display an inline loading state (e.g., skeleton loaders) within the input fields during the asynchronous data fetch. If the API request fails, times out, or returns an error, the system shall safely fall back to rendering all fields as empty and fully editable to prevent screen hanging.

Partial/Empty Data Handling: If any specific data field is null or missing from the user's profile, that field shall remain empty, fully editable, and display a standard helper placeholder.

Format Normalization & Validation: All auto-populated data must strictly pass client-side format validation. If the pre-populated data contains formatting errors (e.g., invalid phone format), the system shall trigger a visible validation error state on that specific field, forcing the user to manually correct it.

Submission Constraint: As defined in FR-ACS-CKO-3.1.1, the primary "Book Trip" button shall remain in a disabled, unclickable state until all three contact fields are fully populated and pass all format validations.

FR-ACS-CKO-1.4 Email Verification Upon screen initialization, the system shall evaluate the authenticated renter's email verification status.

Verified Email

If the renter already has a verified email address, the system shall auto-populate the Email field in a read-only state and display a green verification icon (✓). No verification action shall be displayed.

Missing / Unverified Email

If no verified email exists, the Email field shall remain editable and display the placeholder text "Enter your email".

The Verify button shall remain disabled until a valid email format is entered.

Once a valid email address is entered, the Verify button shall become enabled.

Email Verification Flow

Clicking Verify shall navigate the renter to the Email OTP Verification Screen.

Data Sync Engine: Input rules, format scanning, and 6-digit OTP lifecycles are processed under the FR-ACS-AFM-4 Email Verification Feature.

Upon successful condition within FR-ACS-AFM-4, the system shall automatically return the renter to this request booking interface with the Email field shall be updated to a verified, read-only state.

A green verification icon (✓) shall be displayed.

The verification modal shall close automatically.

If the renter clicks to back to the request booking before successful verification:

The renter shall be returned to the Booking Request screen.

The email verification state shall remain unchanged.

Cross-Session Verification Sync Constraint: The system shall support cross-device and cross-session verification synchronization to prevent user drop-offs. If the renter completes the email verification process on a secondary device or application session (e.g., the RideArc mobile app) and returns to the active web Booking Request screen:

Upon triggering a page refresh (F5) or when the browser window regains active focus, the system shall silently re-evaluate the user's active verification profile from the server.

This background synchronization shall strictly not disrupt, reset, or release the ongoing 15-minute booking hold timer.

If the system detects the email_verified status is now TRUE, it shall automatically transition the Email input field to the verified read-only state, display the green verification icon (✓), close any active verification modals, and re-evaluate the "Book Trip" button's enabled state.

FR-ACS-CKO-1.5 Interaction with Booking Hold Countdown

Email Verification Pause Constraint: When the renter is directed to the Email OTP Verification screen, the 15-minute booking hold timer shall temporarily freeze/pause. The system shall display a message: "Vehicle still reserved. Verify your email to continue."

The timer shall be paused for a maximum of 10 minutes.

If verification is not completed within 10 minutes, the system shall automatically release the vehicle hold.

Upon successful verification within the 10-minute window, the timer shall resume counting down from where it paused (it shall not reset, and it must not keep counting down in the background during the pause).

Payment Method Setup Constraint: Unlike the Email Verification process, the active booking hold timer shall strictly not pause while the renter is adding, changing, or managing their payment methods via the external Stripe interface. The countdown shall continue running in the background.

Post-Action Expiration Handling: Upon the renter returning to the active Booking Request screen (after completing or cancelling the Stripe setup flow), the system shall immediately re-evaluate the server-side hold timer.

If the 15-minute global hold expired while the renter was interacting with the Stripe interface, the system shall instantly invalidate the booking session and automatically release the vehicle hold.

The system shall display the standard expiration message: "Your reservation has expired. Please restart your booking if the vehicle is still available." and disable the "Book Trip" button, as defined in FR-ACS-CKO-1.2.

## FR-ACS-CKO-2: Payment Method

FR-ACS-CKO-2.1 Payment Method Display

FR-ACS-CKO-2.1.1 The system shall retrieve and display all payment methods linked to the renter's Stripe Customer account.

If no payment method exists:

Display the message: "No payment method added."

Display a primary button labeled "Manage Payment Methods".

Clicking the button shall launch the Stripe payment method management flow.

If one or more payment methods exist:

The modal shall display each payment method including:

Card brand (e.g., Visa, Mastercard, American Express)

Masked card number (e.g., Visa •••• 1234)

Radio button indicating the currently selected payment method

Only one payment method may be selected at a time.

FR-ACS-CKO-2.1.2 Payment Method Selection

Payment Method Selection:

If the renter has a previously used valid payment method from the most recent successful payment, the system shall pre-select that payment method when the screen is initialized.

If no previously selected payment method exists, the system shall automatically pre-select the renter's Default payment method, if available.

If the previously selected payment method is no longer valid (e.g., expired, removed, or unavailable), the system shall automatically fall back to the Primary (Default) payment method.

Clicking a different payment method shall deselect the previously selected payment method, update the radio button state, and ensure that only one payment method is selected at any time.

FR-ACS-CKO-2.2 Change Payment Method

The modal shall display a "Change Payment Method" action.

Clicking "Change Payment Method" shall launch the Stripe Customer payment method management flow.

The system shall not provide manual input fields for card information or bank account information. All payment method management shall be handled exclusively by Stripe.

Post-Stripe Success Synchronization: Upon successful completion of the Stripe flow, the system shall automatically return the renter to the Booking Request screen and refresh the payment method list. The system shall automatically pre-select the newly added payment method as the active choice. Immediately following this, the system shall re-evaluate the form validation state and instantly enable the "Book Trip" button if all other validation conditions (e.g., contact info, verified email, and active hold timer) are satisfied.

If the Stripe flow is cancelled or fails, the system shall:

Display the message: "Unable to update your payment methods. Please try again."

Keep the existing payment method list unchanged.

## FR-ACS-CKO-3: Floating Trip Summary Card

A persistent right-aligned summary card component that provides a read-only review of trip boundaries, vehicle details, and exact transaction price lines before payment execution.

FR-ACS-CKO-3.1 Vehicle Imagery & Contextual Headers:

The card shall render a high-resolution photo container displaying an exterior shot of the selected vehicle unit on top.

Directly below the photo, a typographic text header shall render the exact vehicle year and model title string.

Directly below the title text, the system shall align two read-only specification tags accompanied by small design icons: Seating capacity (e.g., 4 Seats) and Powertrain classification (e.g., Electric).

FR-ACS-CKO-3.2 Staged Scheduling Parameters:

Below vehicle summaries, the card structures a grey-tinted parameter box mapping the active trip details:

Dates Section: Displays a data field labeled "DATES" pre-populated with selected Start Date/Time and End Date/Time in the Vehicle View.

Rental Duration Calculation Logic (Updated): The system shall calculate the total rental duration using strict 24-hour blocks with a 29-minute grace period.

Durations between 0:00 and 24:29 shall be counted as 1 rental day.

Durations between 24:30 and 48:29 shall be counted as 2 rental days, and so forth.

(Example: A trip from 10:00 AM today to 11:00 AM tomorrow totals 25 hours, which exceeds the 29-minute grace period, and therefore shall be charged as 2 full days).

The Base Trip Fee shall be calculated using the total rental days multiplied by the applicable daily rental rate.

Location Section: Displays a data field labeled "PICKUP LOCATION" pre-populated with the exact geocoded address string or airport hub code chosen by the renter.

FR-ACS-CKO-3.3 Pricing Calculation:

FR-ACS-CKO-3.3.1 All monetary values shall be displayed in USD using standard digit grouping separators (e.g., $1,000,000.00).

FR-ACS-CKO-3.3.2 The card surfaces itemized financial cost tracking lines below the parameter box, detailing a transparent breakout ledger of upfront calculations:

Base Trip Fee: Displays an item line showing the base cost formula aligned directly to its mathematical dollar computation.

Dynamic Pricing Re-Validation Constraint: Upon initialization of the Booking Request screen, the system shall execute a strict server-side re-validation of the vehicle's current pricing parameters (e.g., Daily Rate, applicable discounts) to prevent pricing discrepancies.

If the backend detects that the newly fetched pricing parameters differ from the pricing payload passed from the Vehicle Details page (e.g., due to a recent price modification by the Host), the system shall automatically recalculate and update the line-item ledger matrix to reflect the accurate, real-time cost.

The system shall immediately trigger a persistent, high-visibility warning banner above the pricing summary card reading exactly: "The host has recently updated the pricing for this vehicle. Please review the updated total before completing your booking."

The system shall allow the renter to proceed with the updated pricing or cancel the booking request.

Platform Service Fee: Displays the platform handling fee layer.

The system shall evaluate the trip length: if the booking duration is under 30 days, it shall apply the flat platform fee configured via the Admin Portal (e.g., $15.00); if the booking duration is 30 days or longer, this row shall display $0.00

Pickup Fee: Displays the fixed delivery/location custom surcharge set up by the vehicle Host during their handover station setup.

Tax: Displays the real-time calculated tax amount fetched dynamically from the Stripe Tax API based on the vehicle's exact GPS pickup coordinates

FR-ACS-CKO-3.3.3 Payment Summary: The checkout summary shall clearly distinguish between final payable charges and the pre-authorization to prevent renter confusion regarding their payment method's available balance

Total Trip Cost: Represents the actual amount to be captured if the booking is accepted by the Host (Base Trip Fee + Platform Service Fee + Pickup Fee + Tax).

Total Required Authorization: To accurately reflect the true financial impact on the renter's card at the time of booking, the system shall calculate and display the absolute total pre-authorization hold amount. The formula is explicitly: [Total Trip Cost].

Transparency Disclaimer: Directly below the Total Required Authorization amount, the system shall display an explicit helper text reading: "A temporary hold of [Total Required Authorization] will be placed on your card when you request to book. If approved, you will only be charged the Total Trip Cost. The pre-authorization will be released after your trip."

FR-ACS-CKO-3.4 Tax Stripe API Timeout Fallback Constraint:

The system shall calculate the applicable tax using the Stripe Tax API based on the selected pickup location.

API Timeout Threshold: The system shall enforce a strict API timeout threshold of 2.5 seconds for the Stripe Tax API request. If the request exceeds this threshold, or if the API returns an error/unavailable status, the system shall immediately trigger the fallback protocol.

Fallback Protocol: The system shall automatically apply the latest cached tax rate for the corresponding tax jurisdiction without interrupting the checkout flow. If no cached tax rate is available, the system shall apply the default fallback tax rule defined by the business.

Checkout Prevention & UX Constraint: If the Stripe Tax API fails/times out AND no cached rate exists AND no default fallback rule is configured, the system shall safely halt the checkout process to prevent financial inaccuracies:

The primary "Book Trip" action button shall instantly transition to a disabled, non-interactive state.

The system shall display a high-visibility inline error message within the pricing matrix reading exactly: "Tax calculation is temporarily unavailable for this location. Please try again later."

The backend validation engine shall strictly block any forced booking submission attempts originating from the client.

Unresolved GPS Coordinates Contingency: If the selected pickup location lacks valid GPS coordinates or fails to resolve geographically, the system shall immediately bypass the Stripe Tax API call and trigger the fallback protocol.

E1: Real-Time Tax (Optimal State): If the Stripe Tax API responds successfully within 2500 milliseconds (2.5 seconds), the system shall display the exact real-time tax amount based on the pickup location.

E2: Timeout & Failure Silent Fallback: The system shall enforce a strict API timeout threshold of exactly 2.5 seconds. If the request exceeds this threshold, or if Stripe returns an error/unavailable status, the system shall silently suppress the error and automatically apply the latest cached tax rate for the corresponding geographic zone. The checkout flow shall not be blocked or interrupted.

E3: Empty Cache Contingency: If the fallback protocol is triggered but the tax cache for the specific geographic zone is empty or undefined, the system shall apply a globally configured default fallback tax rate (e.g., standard state base rate defined in the CMS) to prevent checkout blockage.

E4: Reconciliation & Audit Logging (Financial Risk Mitigation): Whenever a cached or default fallback tax rate is applied to a transaction, the backend system shall flag the booking. If the applied fallback tax amount ultimately differs from the actual calculated Stripe tax liability (resulting in an overcharge or undercharge), the system shall generate an immutable audit log detailing the discrepancy variance. This log shall be automatically routed to the Admin/Finance dashboard for post-trip review, financial reconciliation, or manual adjustment to ensure strict tax compliance.

FR-ACS-CKO-3.5 Submission Action:

Pinned below the price calculation matrix, a large primary blue button labeled exactly "Book Trip" shall initialize as disabled on screen load and remain inactive until all required contact information fields are populated and the email field is verified.

Directly below the action button, the system displays a low-visibility read-only legal copy disclaimer string reading exactly: "ⓘ By clicking 'Book Trip', your request will be sent to the Host. You will NOT be charged now. Once approved, an invoice with a payment link will be sent to your email to complete booking.".

Renters must explicitly check a box stating: "I acknowledge that ArcShare does not provide vehicle insurance for this trip. I agree to provide my own valid personal or commercial auto insurance coverage" before the "Book Trip" button becomes enabled.

Explicit Consent Checkbox: A checkbox for active policies must be displayed directly above the "Book Trip" button. It shall be strictly unchecked by default.

Action Button Gate: The "Book Trip" button shall remain disabled until this consent checkbox is actively checked.

## FR-ACS-CKO-4: Booking Confirmation

FR-ACS-CKO-4.1 Submission Validation

FR-ACS-CKO-4.1.1 Form Validation

The Book Trip button shall remain disabled until all of the following conditions are satisfied:

All fields in contact information are completed.

All input values pass format validation (e.g., valid email address and phone number).

One Payment Method is selected.

The explicit Legal Consent Checkbox (Car Sharing Agreement) is actively checked by the renter.

Format Error State: If any input field contains a value but fails client-side regex format validation (e.g., malformed email address or invalid phone number pattern), the system shall instantly trigger a visual error state. The specific input field shall be highlighted with a red border, a specific inline error message shall be displayed directly below it, and the "Book Trip" action button shall be strictly forced into a disabled, non-interactive state.

If the renter's email is not verified, the Book Trip button shall remain disabled and the system shall display the message:

"Verify your email to continue booking."

FR-ACS-CKO-4.1.2 Booking Submission

When the renter clicks Book Trip, the system shall:

Verify that the current vehicle hold is still active.

Final Availability Verification: The backend system shall execute a final, strict real-time check to verify the vehicle's calendar availability immediately upon receiving the submission request, prior to processing any payment authorization.

Concurrent Booking Interception: If the vehicle was successfully booked by another user at the exact same time (race condition) or is otherwise no longer available, the backend shall strictly block the submission and prevent any payment charges. The system shall intercept the routing flow and display a persistent error modal stating exactly: "This vehicle was just booked by another user. Please select another vehicle."

Submit the booking request only if all validation and final availability checks pass.

If the booking hold has expired, the system shall execute the expired booking hold flow defined in FR-ACS-CKO-1.2 Hold Countdown.

To prevent duplicate bookings and duplicate payment requests, the system shall ignore repeated submission attempts while the current booking request is being processed.

Cross-Tab Submission Invalidation: Upon the first valid booking submission attempt in one active tab (Tab A), the system shall immediately broadcast a state update to all other open tabs (Tab B, Tab C) containing the same booking session.

Any remaining open tabs for this specific vehicle shall automatically transition to an invalid state.

The system shall disable the "Book Trip" button on the inactive tabs and display an overlay message reading exactly: "This booking has already been processed in another window or tab. Please go to your Trips dashboard."

Idempotency Constraint:

Anti-Double Submit & Loading State (Idempotency): Upon the first valid click, the system shall immediately transition the "Book Trip" button into a disabled loading state (e.g., displaying a loading spinner). To prevent duplicate bookings and double charges, the backend shall generate and enforce a unique idempotency key for the transaction session, actively intercepting and completely ignoring any rapid, redundant physical clicks or duplicate network payloads.

Final Availability Verification: The backend system shall execute a strict real-time check to verify the vehicle's calendar availability prior to processing payment. If the vehicle was booked by another user during the checkout process (race condition), the system shall block the submission, abort the payment, and display: "This vehicle was just booked by another user. Please select another vehicle."

Stripe Authorization: If validation and availability checks pass, the system shall securely transmit the payment payload to the Stripe API to place the pre-authorization hold for the exact amount of the Total Trip Cost.

Routing: Only upon receiving a successful authorization success token from Stripe shall the system officially confirm the booking and route the renter to the Booking Confirmation screen.

FR-ACS-CKO-4.1.3 Booking Request Processing

Upon successful validation, the system shall submit the booking request and navigate the renter to the Booking Confirmation screen.

## FR-ACS-CKO-5: Payment Pre-Authorization Lifecycle

To secure the transaction without prematurely charging the renter, the system shall implement a mandatory pre-authorization flow via Stripe.

FR-ACS-CKO-5.1 Mandatory Hold at Request: When the renter successfully submits a booking request, the system shall not capture the funds. Instead, it shall place a mandatory Pre-Authorization Hold on the renter's payment method for the exact amount of the Total Trip Cost.

FR-ACS-CKO-5.2 Capture on Host Approval: If the Host explicitly accepts the booking request, the system shall automatically trigger the capture of the previously held funds to secure the confirmed trip.

FR-ACS-CKO-5.3 Release on Host Decline or Expiry: If the Host declines the booking request, or if the request auto-expires due to no response, the system shall immediately void the pre-authorization hold. This releases the funds back to the renter's available balance without executing a formal refund process.

# Summary Table

| Element / Target | Functional Operation Requirement | Error / Fallback Trigger |
|---|---|---|
| Booking Hold Timer | Reserves the vehicle asset for the authenticated renter upon checkout viewport initialization. Tracks a real-time countdown fetched via CMS settings (Default: 15 minutes). | The localized countdown timer hits zero (00:00) prior to form submission. The system invalidates the session , hard-locks all inputs , and forces a manual "Back to Vehicle Details" CTA overlay. |
| Email Input Box | Evaluates user database session properties asynchronously on initialization to determine verification status. If email_verified = TRUE, mutes the row into a hard-locked, read-only state with a green check status icon. | Database session maps to an unverified email string or null asset entry. The text area remains open, initializing with a desaturated helper placeholder string reading exactly: "Enter your email". |
| Verify Inline Button | Standard form inline action control node mapping directly to regex alphanumeric evaluation logic. Clicking launches the internal 6-digit email OTP verification browser screen layout. | Renter supplies an incomplete username prefix, missing @ boundary, or domain. The control node enforces a hard-locked, unclickable state (grayed-out). |
| Tax | Programmatically passes vehicle fulfillment GPS coordinate strings directly to the third-party Stripe Tax API to fetch live localized tax rates. | The external API call encounters cross-origin infrastructure drops or connection latency. System suppresses runtime error codes and automatically applies the latest cached regional tax jurisdiction percentage. |
| Total Price Ledger Sum | Computes the upfront master billing invoice total using the rigid algebraic calculation formula: Base - Discount + Trip+ Pickup + Tax. | The validation parser checks the mathematical matrix layout. |
| Book Trip Button | Large primary blue action control node pinned below the summary layout stack. Dispatches an uncharged transaction request packet directly to the Host review queue. | Any contact field or the email address has not successfully completed its OTP registration cycle. Submit actions are disabled. |
| Duplicate Submit Gate | Tracks synchronous state processing parameters the instant a renter clicks the primary confirmation button. | Renter triggers rapid, repeated physical clicks on the active action node during ongoing server handshake delays. System intercepts and completely ignores duplicate network submission events. |

# ✅ Profile Management

# Software Requirements Specification: Profile Management

The Profile Management flow allows the user to display their public marketplace identity card to other platform users.

| Attribute | Details |
|---|---|
| Actor | Renter, Host |
| Trigger | The system shall render Profile Management interface when the user triggers: Clicking “Profile” in the personal menu breakdown. |

## FR-ACS-PFM-1. View Profile

The user views a read-only summary of their public platform identity and verification statuses.

FR-ACS-PFM-1.1: Entry & Display

Clicking the "Profile" icon in the navigation system triggers the profile retrieval pipeline.

The system shall display a top-aligned, read-only summary container showing the user's Profile Photo, Display Name, Location, and "Member Since" date. If the user has not provided a Profile Photo, Display Name, or Location, the system shall display the default values configured for newly created accounts. The "Member Since" date shall display the account creation date.

Empty Data Fallback Constraint: For newly created accounts where the user has not yet inputted personal data, the View Profile screen shall apply the following read-only fallback states to prevent empty data gaps:

Profile Photo: The system shall render a default placeholder avatar silhouette graphic.

Display Name: If the name is null, the system shall display a default fallback string reading exactly: "ArcShare Member".

Location: If the location is null, the system shall completely hide the location row indicator from the UI.

Introduction: If the bio is null, the system shall display a desaturated placeholder text string reading exactly: "No introduction provided yet."

Member Since: This metric is system-generated upon registration and shall always be displayed (e.g., "Member since Oct 2026").

FR-ACS-PFM-1.2: Edit Profile Routing

The screen shall display a prominent blue button labeled "Profile Edit" containing a settings gear configuration icon inside the header card.

Tapping this "Profile Edit" button shall redirect the user to the Edit Profile configuration screen.

FR-ACS-PFM-1.3: Introduction Content Display

The screen shall display an "Introduction" content card with an identity badge icon, rendering the user's custom paragraphs describing their host profile background and car sharing interests. Tapping this card block area performs no action (read-only state).

FR-ACS-PFM-1.4: Verification Status Display

The bottom area of the form interface view shall render a dedicated unified card zone container box labeled "Verification Status" to mirror active security parameters:

Phone Number Row: Displays the status of the user's mobile phone number

Email Row: Displays the status of the user's email address

The system shall dynamically evaluate the verification state of each data field:

If Verified: The row enters a read-only state, rendering a blue validation checkmark badge labeled "Verified". Clicking this row performs no action.

If Not Verified: The row renders an interactive text link labeled "Verify Now".

Clicking “Verify Now” Now immediately routes the user to the Account Management Screen.

## FR-ACS-PFM-2. Edit Profile

The user updates their custom profile details, introduction statement, and residential city.

FR-ACS-PFM-2.1: Entry & Initialization

Clicking "Profile Edit" on the Profile View Screen opens a form pre-filled with the user's current data.

The top navigation header bar framework must render the title "Edit Profile".

FR-ACS-PFM-2.2: Edit Photo Constraint

FR-ACS-PFM-2.2.1 The system shall display the Host's profile photo in a circular avatar at the top of the screen.

If a profile photo already exists, clicking the avatar shall open the device image picker, allowing the Host to:

Take Photo

Upload from Gallery

If no profile photo exists, the system shall display a default avatar with two action buttons:

Take Photo

Upload from Gallery

Selecting Take Photo shall request camera permission (if required) and launch the device camera.

Selecting Upload from Gallery shall open the device photo library.

FR-ACS-PFM-2.2.2 Validation Rules

Accepted File Formats: .jpg, .jpeg, .png, .heic.

Maximum File Weight Ceiling: 5MB.

Error Handling: Invalid file types or payloads exceeding 5MB trigger a red validation text block: "Upload failed. Please check file type/size and try again."

FR-ACS-PFM-2.2.3 Save Changes

After a valid image is selected, the system shall display the new image as a preview.

The selected image shall remain in a temporary state and shall not update the Host profile until the Host clicks Save Changes.

If the Host leaves the screen without saving, the selected image shall be discarded and the previously saved profile photo shall remain unchanged.

FR-ACS-PFM-2.3: Legal Name Constraint (Strictly Read-Only Updated)

Global Lock State: To enforce strict legal compliance and trust for the Car Sharing Agreement, the "Display Name" / "Legal Name" field shall be permanently rendered in a strictly read-only (disabled) state within the Edit Profile screen at all times.

Data Population: The system shall automatically populate this field using the legal name acquired during the initial Identity Verification, Checkout, or Host Onboarding flows. The user shall not be permitted to manually edit or modify this text field.

FR-ACS-PFM-2.4: Edit Introduction

FR-ACS-PFM-2.4.1 The system shall provide an expansive text area field box labeled "Introduction" pre-populated with current biography copy text rows.

Clicking inside the text area focuses the cursor and enables text input.

Counter Logic: The bottom right area of the frame container must display a real-time character counter in the format: [Current Count] / 1000 characters. Once the string reaches 1000, the system blocks further text field keystrokes.

FR-ACS-PFM-2.4.2 Save Changes

The updated display Introduction shall not be saved until the Host clicks Save Changes.

If the Host leaves the screen without saving, all unsaved changes shall be discarded and the previously saved display Introduction shall remain unchanged.

FR-ACS-PFM-2.5: Edit Date of birth

FR-ACS-PFM-2.5.1 The system shall display a Date of Birth field.

If the user has previously provided a Date of Birth, the field shall be automatically populated and displayed in a read-only state.

If no Date of Birth exists, the field shall remain editable and display the placeholder "MM/DD/YYYY".

The user may enter the Date of Birth by typing directly into the field or selecting a date from the date picker.

Once the Date of Birth has been successfully saved, it shall become read-only and cannot be edited through the Edit Profile screen.

Any changes to the Date of Birth shall require the user to contact ArcShare Support.

FR-ACS-PFM-2.5.2 Validation Rules

The date shall be entered in the format MM/DD/YYYY.

The entered date shall not be in the future.

Age Constraint: The system shall calculate the host's age in real-time based on the inputted date. To comply with platform onboarding policies, the input shall be strictly blocked if the computed age falls below 21 years old. The system shall display an inline error message: "You must be at least 21 years old to host on ArcShare."

FR-ACS-PFM-2.5.3 Save Changes

The updated display Date of birth shall not be saved until the Host clicks Save Changes.

If the Host leaves the screen without saving, all unsaved changes shall be discarded and the previously saved display Date of birth shall remain unchanged.

FR-ACS-PFM-2.6: Edit Location

FR-ACS-PFM-2.6.1 The system shall provide single-line text input field container boxes labeled "Lives in".

Clicking the text row focuses the input fields to allow text entry.

FR-ACS-PFM-2.6.2 Save Changes

The updated display Location shall not be saved until the Host clicks Save Changes.

If the Host leaves the screen without saving, all unsaved changes shall be discarded and the previously saved display Location shall remain unchanged.

FR-ACS-PFM-2.7: Verification Status Summary

The bottom area of the form interface view shall render a dedicated unified card zone container box labeled "Verification Status" to mirror active security parameters:

Phone Number Row: Displays the status of the user's mobile phone number

Email Row: Displays the status of the user's email address

The system shall dynamically evaluate the verification state of each data field:

If Verified: The row enters a read-only state, rendering a blue validation checkmark badge labeled "Verified". Clicking this row performs no action.

If Not Verified: The row renders an interactive text link labeled "Verify Now".

Clicking “Verify” Now immediately routes the user to the Account Management Screen.

# Summary Table:

| Element | Requirement | Error / Fallback Trigger |
|---|---|---|
| Profile Photo Upload | Allows the Host to upload or replace a profile photo. | The system shall accept .jpg, .jpeg, .png, and .heic files up to 5 MB. If the selected file is invalid, the upload shall be rejected, the current profile photo shall remain unchanged, and an error message shall be displayed. |
| Display Name | Editable text field. If a display name already exists, the system shall automatically populate the field. If no display name exists, the field shall remain empty and display the placeholder "Enter your name". | The updated value shall not be saved until the Host clicks Save Changes. |
| Introduction | Multi-line text area for the Host's profile description. | The maximum length is 1,000 characters. The system shall prevent additional input once the limit is reached. |
| Location | Editable text field for the Host's location. If a location already exists, the system shall automatically populate the field. | Empty values are allowed while editing. Changes shall only be validated and saved when the Host clicks Save Changes. |
| Phone Number | Displays the Host's phone number and its verification status. | If the phone number is verified, the field shall be read-only and display a verified indicator. Otherwise, the field shall remain editable and allow the Host to complete the verification flow. |
| Email Address | Displays the Host's email address and its verification status. | If the email address is verified, the field shall be read-only and display a verified indicator. Otherwise, the field shall remain editable and allow the Host to complete the verification flow. |

# ✅ Account Management

# Software Requirements Specification: Account Management

The Account Settings Management Dashboard serves as the central administrative and compliance control center for authenticated platform users (Hosts and Renters). It provides a secure workspace to manage sensitive account credentials, identity verification states, dual-channel financial instruments, and notification settings.

| Attribute | Details |
|---|---|
| Actor | Renter, Host |
| Trigger | The system shall render Account Management interface when the user triggers: Clicking “Account” in the personal menu breakdown. |

## FR-ACS-ACM-1 Account Settings Main Screen

FR-ACS-MS-1.1 Title Header: The screen displays the main title header "Account Settings" prominently at the top left section of the settings menu layout area.

FR-ACS-MS-1.2 Grouped Navigation Options: Below the title, the menu organizes features into four distinct horizontal row cards:

Password & Security

Driving Verification

Payment Methods

Notifications

FR-ACS-MS-1.3 Action Links: Each individual card features a clickable blue text shortcut on the right margin (e.g., "Change Password & Security >", "Complete Verification Steps >") that instantly navigates the user to that specific sub-flow screen.

FR-ACS-MS-1.4 Menu Rows & Preview Elements

FR-ACS-MS-1.4.1 Password & Security Card: This row includes a text preview displaying the hidden password string as a row of dots (••••••••••••) next to the word "Password:".

FR-ACS-MS-1.4.2 Driving Verification Card: This row includes a green status capsule reading "✔ Approved to Drive" once verification checks are successful. If verification is incomplete, this capsule matches the pending step state logic.

FR-ACS-MS-1.4.3 Payment Methods Card: This row renders inline mini-summary cards showing the active primary billing items saved on file:

A "Primary Payment" box displaying the card type and last 4 digits (e.g., Visa •••• 1234).

A "Payment Method" bank payout connection box showing the bank name and short number (e.g., Chase Bank (...89)).

FR-ACS-MS-1.9 Notifications Card: This row displays a static text block describing active alert preferences: "Receiving real-time alerts for booking requests, payouts, and compliance updates via Email and SMS."

## FR-ACS-ACM-2 Password & Security

This section outlines how users change their current password via SMS/Email channels verification.

FR-ACS-ACM-2.1: The screen shall display the title "Change Password" with the instructional text: "Please select a verification method associated with your account to securely verify your identity."

FR-ACS-ACM-2.2: The screen shall display interactive radio-button selection cards as the primary input, presenting the user's masked communication channels registered on file:

Option A: SMS to XXX XXX 0000 [Masked Phone Number].

This option shall be selected by default upon screen initialization.

Option B: Email to [Masked Email Address] (dynamically rendered if a phone number is associated with the account).

If the email address has not been explicitly verified by the user, this selection card component shall possess a disabled parameter attribute, rendering it grayed-out with an adjacent lock icon and a subtext indicator string reading: "Email verification required to unlock this channel."

FR-ACS-ACM-2.3: A "Send Reset Code" button shall be displayed below the selection options.

FR-ACS-ACM-2.4: Tapping "Send Reset Code" shall validate that a selection has been actively made before dispatching the OTP.

FR-ACS-ACM-2.5: If no verification method is selected when the button is tapped, the system shall display an inline validation error: "Please select a verification method to continue."

FR-ACS-ACM-2.6: Upon successful selection and button trigger, the system shall generate and send a 6-digit OTP to the chosen contact method and navigate the user to the OTP Verification screen.

FR-ACS-ACM-2.7: Upon successful OTP verification, the system shall navigate the user to the Create Password screen.

FR-ACS-ACM-2.8: Upon tapping "Confirm" on the new password screen, the system shall save the password, update the main settings state configuration, and navigate the user to the Password Update Successful screen.

## FR-ACS-AFM-3 Email Verification

FR-ACS-AFM-3.1: The screen shall display the title "Verify Your Email" with the instructional text: "Please enter the email address you wish to associate with your account to receive a security verification code."

FR-ACS-AFM-3.2: The screen shall display a text input field labeled "Email Address" as the primary input. The primary action button below the input field shall be labeled precisely "Send Verification Code" and shall remain disabled until the user inputs a text string that matches a valid email regex (e.g., name@domain.com).

FR-ACS-AFM-3.3: Tapping "Send Verification Code" shall trigger client-side format validation, followed immediately by a server-side uniqueness check before dispatching any OTP.

Uniqueness Validation: The backend system shall query the active user database to verify whether the entered email address is already registered and verified by another existing account.

Duplicate Condition (Fail): If the email address already exists in the system, the backend shall reject the request and block the OTP generation. The system shall remain on the current screen, clear the input field, and display a prominent inline red error message reading exactly: "This email address is already associated with another account. Please use a different email."

Unique Condition (Pass): If the email address is strictly unique, the system shall submit an asynchronous POST request to the authentication gateway, generate a 6-digit numeric OTP, transmit the code to the typed email address, and smoothly transition the interface to the OTP Verification Screen.

FR-ACS-AFM-3.4: The OTP Verification screen shall render exactly 6-digit, sequential numeric block fields for code entry, accompanied by an automatic countdown timer reading "Code expires in 05:00".

FR-ACS-AFM-3.5: The system shall validate the 6-digit input string instantly upon entry of the final digit.

Pass Condition: The system mutates the database profile field email_verified to true, updates the parent settings state configuration, and redirects the user to an execution success screen.

Fail Condition: The system rejects the state change, displays an inline red error string reading "Incorrect code. Please check your inbox and try again.", and clear the text input nodes.

FR-ACS-ACM-3.6 OTP Expiration & Lockout Constraints: To prevent brute-force attacks and handle abandoned states, the system shall enforce the following strict OTP limits during Email Verification:

Expired OTP: If the 05:00 countdown timer reaches 00:00, the system shall disable the input fields and display an inline error: "Verification code expired. Please request a new code." The "Resend Code" action shall become active.

Max Incorrect Attempts: If the user enters an incorrect OTP 5 consecutive times, the system shall block further inputs and disable the resend function for a 5-minute cooldown period. The system shall display: "Too many failed attempts. Please try again in 5 minutes."

Abandonment / Go Back State: If the user exits the verification screen (e.g., navigating back to the Request Booking screen or Account Settings) due to a lockout or expired code without completing verification, the system shall safely terminate the OTP session. The user's email status shall strictly remain unverified, seamlessly triggering the disabled states and warning banners in the parent screens (e.g., disabling the "Book Trip" button).

## FR-ACS-AFM-4 Payment Methods - Renters

FR-ACS-AFM-4.1 Payment Methods List Screen

The Payment Methods screen shall display all payment methods linked to the user's Stripe Customer account.

If no payment method exists, the system shall:

Display the message: "No payment method added."

Display a primary button labeled "Add Payment Methods".

If one or more payment methods exist, the system shall:

Display each payment method with the card brand, masked card number (e.g., Visa •••• 1234)

Display an "Manage in Stripe" button.

Expired State: If a card is expired (Timeline boundary ≤ 0 days), the system shall display a "Red Expired Badge" and render the card element in a greyed-out/disabled state. The system shall strictly block the "Set as Default" action and prevent this card from being selected for any booking payments.

Default Card Expiry Warning: If the expired card is currently designated as the Default Payment Method, the system shall display a persistent global red warning banner at the top of the screen reading exactly: "Your default payment method has expired. Please add or select a new default card to continue booking

FR-ACS-AFM-4.2 Default Payment Method

The system shall allow the user to designate one payment method as the Default Payment Method.

Only one payment method may be marked as the default at any time.

Clicking "Set as Default" on a payment method shall immediately update the default payment method and remove the default designation from the previously selected payment method.

Single Payment Method Constraint: If the user's payment list contains exactly one (1) valid payment method, the system shall automatically designate it as the Default Payment Method. The system shall strictly prevent the user from unsetting or removing its default status.

Unset Restriction Constraint: The system shall not provide an explicit "Unset Default" action for any payment method. The default designation can only be removed from a card by explicitly clicking "Set as Default" on a different alternative payment method within the list

The default payment method shall be identified with a "Default" badge in the payment method list.

Changing the default payment method shall not launch Stripe. Stripe is used only to add, update, or remove payment methods. The default selection is managed exclusively within ArcShare.

Active Trip Retention Constraint: The system shall strictly prevent the renter from deleting or removing the Default Payment Method if they currently have an active booking in the Pending, Check-in, In Progress, or Check-out phases, or if they have an unresolved post-trip dispute. The UI shall disable the removal action for this card and display a tooltip explaining that the card is linked to an ongoing trip.

Active Hold Lock Constraint: In accordance with the payment lock policy, any specific payment method currently carrying an active pre-authorization hold cannot be removed from the system..."

FR-ACS-AFM-4.3 Stripe Payment Method Management

Clicking "Link Bank Account" or “Manage in Stripe” shall launch the Stripe Financial Connections payment method setup flow.

The system shall not provide manual input fields for Bank Name, Routing Number, or Account Number. All sensitive banking information shall be handled exclusively by Stripe.

Upon successful completion, the system shall refresh the payment method list and display the newly added payment method.

If the Stripe flow fails or is cancelled, the system shall:

Display the message: "Unable to add your payment method. Please try again."

Keep the existing payment methods unchanged.

## FR-ACS-AFM-5 Payout Methods - Hosts

FR-ACS-AFM-5.1

The Payout Methods screen shall display all payout methods linked to the host's Stripe Customer account.

If no payment method exists, the system shall:

Display the message: "No payout method added."

Display a primary button labeled "Link Bank Account".

If a payout methods has been successfully linked, the system shall:

Display each payout method with the card brand, masked card number (e.g., Visa •••• 1234) with a green verified checkmark.

Display an "Change Payout Method" button.

FR-ACS-AFM-5.2 Stripe Payout Method Management

Clicking "Link Bank Account" or “Change Payout Method” shall launch the Stripe Financial Connections payment method setup flow.

The system shall not provide manual input fields for Bank Name, Routing Number, or Account Number. All sensitive banking information shall be handled exclusively by Stripe.

Upon successful completion of the Stripe Financial Connections flow, the system shall:

Close the Stripe Financial Connections modal.

Update the screen to display the newly linked payout account.

Display the linked bank account with a green verified checkmark (✅).

If the Stripe Financial Connections flow fails, is cancelled, or no bank account is successfully linked, the system shall:

Display the message: "Unable to link your bank account. Please try again."

Keep the current linked payout account unchanged, if one already exists.

Keep the "Link Bank Account" or "Change Payout Method" button available so the host can retry linking a payout account.

FR-ACS-AFM-5.3 Invalidated Payout Method: If a previously verified bank account becomes invalid (e.g., closed account, name mismatch) and triggers a payout failure via Stripe webhook, the system shall strictly enforce the following synchronization:

Status Reversion: The system shall immediately revoke the green verified checkmark (✅) on the Payout Methods screen and update the status to an invalid/error state.

Warning Display: The screen shall display a prominent red banner reading exactly: "Payout failed — update your bank details.".

Payout Suspension: All future automatic scheduled payouts shall be paused until the host successfully re-verifies a new bank account using the "Change Payout Method" action.

Admin Flagging: If the payout fails for 3 consecutive attempts, the system shall flag the account for Admin review and temporarily disable instant payouts.

## FR-ACS-AFM-6 Tax Information Management

This section allows Hosts to securely view and manage their mandatory tax reporting credentials, including their Legal Name, Tax Code (SSN/EIN), and Billing Address, ensuring continuous compliance with financial regulations.

FR-ACS-AFM-6.1 Access & Overview Interface

The system shall display a dedicated card or section titled "Tax Information" within the Account Settings interface.

The summary view shall display the Host's Legal Name, a securely masked preview of their active Tax Code (e.g., SSN/EIN: •••••6789), and their current Billing Address.

An action button/link labeled "Edit Tax Info" shall be available to enter the detailed modification mode.

FR-ACS-AFM-6.2 Legal Name Constraint (Read-Only)

To enforce strict legal and financial compliance, the Legal Name field shall be rendered in a permanently disabled, strictly read-only state within this interface.

The system shall display a helper text below the field: "Your legal name is verified. To request a change due to a legal name update, please contact ArcShare Support."

FR-ACS-AFM-6.3 Tax Code (SSN/EIN) Management

Input Field: The system shall provide a secure input field labeled "Personal/Business Tax Code (SSN / EIN)".

Masking & Toggle: By default, the inputted characters shall be securely masked (e.g., •••••••••). A Show/Hide toggle icon shall be provided to temporarily reveal or conceal the value.

Validation Rules: The system shall inherit the strict validation rules from the Host Onboarding phase:

Must contain exactly 9 numeric digits.

Auto-format rule: The system shall automatically strip standard formatting characters (e.g., dashes "-" or spaces) inputted or pasted by the user.

Anti-Fraud check: The system shall reject known fake patterns (e.g., "000000000", "123456789") and display an inline error: "Invalid SSN/EIN format. Please enter a valid number."

FR-ACS-AFM-6.4 Billing Address Configuration

The system shall provide input fields to modify the Host's Billing Address, which includes: Street Address, City, State (dropdown), and ZIP Code (5-digit numeric).

P.O. Box Restriction: The system shall strictly block addresses containing "P.O. Box" or variations, displaying a validation error: "A physical address is required for tax reporting purposes. P.O. Boxes are not permitted."

FR-ACS-AFM-6.5 Save & Synchronization

A primary action button labeled "Save Tax Information" shall be anchored at the bottom of the form. The button shall remain disabled until all editable fields pass client-side validation.

Upon clicking "Save Tax Information", the system shall submit the updated payload to the backend and securely synchronize the updated Tax Code and Address with the connected Stripe Connect account.

Upon successful synchronization, the system shall return the UI to the read-only overview state (FR-ACS-AFM-6.1) and trigger a green success toast notification: "Tax information updated successfully."

# Summary Table

| Field | Requirement | Error Trigger |
|---|---|---|
| Password & Security | Requires the user to select a verified channel (SMS or Email) to receive a reset OTP. | Unverified Email: The Email channel option is strictly disabled (locked) with a lock icon and helper text if the email is unverified. |
| Email Verification | Requires a valid email format and dispatches a 6-digit OTP to verify ownership. | Duplicate Email: Blocks OTP and displays "This email address is already associated with another account."  OTP Lockout: 5 incorrect attempts to disable inputs for a 5-minute cooldown. |
| Payment & Payout Addition | Handled exclusively via Stripe UI. The system strictly provides no manual inputs for Card Number, CVC, or Bank Routing. | Stripe Fail/Cancel: Displays "Unable to update your payment/payout methods" and leaves existing lists unchanged. |
| Default Payment Method | Allows exactly one card to be designated as default. | Single Card Lock: Cannot unset default if it is the only card on file. <br>Active Trip Lock: Strictly prevents deletion if the card is tied to an active trip or an active pre-authorization. |
| Payment Card Status Badges | Visually tracks the expiration timeline of saved payment methods. | Expiring Soon (≤30 days): Displays an orange warning badge.  Expired (≤0 days): Displays a red badge, greys out the card, and prevents it from being set as default. |
| Payout Method Status (Host) | Displays the linked bank account with a green verified checkmark (✅). | Invalidated Bank: If Stripe reports a bank failure later, the system revokes the ✅ badge, pauses scheduled payouts, and flags the account for Admin review after 3 consecutive fails. |

# ✅ Renter Trip Management

# Software Requirements Specification: Renter Trip Management

The Renter Trip Management feature provides a centralized workspace for renters to track, monitor, and execute operational phase changes on their active and historical car rental bookings. This component governs the core behavioral transitions of a booking from initial payment confirmation through vehicle pickup, verification, return checklist execution, and closing settle routines.

| Attribute | Details |
|---|---|
| Actor | Renter |
| Trigger | The system shall render the trip management interface when the renter triggers one of two entry paths: The renter navigates to the personal account settings hub and clicks the "My Trips" module navigation container. The system executes an automatic routing redirection immediately after the renter completes a successful vehicle payment on the Checkout screen. |

## FR-ACS-TRM-1. Trip Management Header

The system shall display a unified control header area at the top of the "My Trips" viewport screen layout consisting of three distinct functional interaction sub-components arranged vertically.

FR-ACS-TRM-1.1 Booking Search Bar

The system shall display a search bar placeholder text string "Search trips..." inside the input box layer whenever the field contains zero character entries.

The system shall match inputted text characters against three specific card attributes: the Host Name string, the Vehicle Make string, and the Vehicle Model string values.

Empty Search State: If the inputted text characters do not match any active trip records, the system shall replace the list layout with a centralized, desaturated empty state placeholder.

The system shall render a clickable clear icon (X) on the input field layer.

The system shall instantly erase the active text query, clear the field variables to an empty state, and restore the full chronological list of trips in the viewport layout the exact moment the renter taps the clear icon (X).

FR-ACS-TRM-1.2 Trip Status Tabs

The system shall display a segmented, horizontal tab navigation bar placed directly underneath the booking search field layer to isolate rental trip records based on their operational phase.

The system shall map the global FR-ACS-BKG-1 statuses to the horizontal list filters using the following matrix:-TRM-1.2

The "All" Filter Tab: Shows all trips regardless of their status.

The "Active Trip" Filter Tab: Restricts the master tabular list rendering strictly to records matching these active statuses: Pending Approval, Pending Payment, Check-in, In Progress, and Check-Out.

The "Finished trip" Filter Tab: Restricts the master tabular list rendering strictly to records matching these completed or closed statuses: Finished, Cancelled (including Renter Cancelled & Host Cancelled), Approval Rejected, Approval Expired, Payment Failed, and Payment Expired

UI Constraints & Filtering Logic:

The system shall let the renter select only one tab at a time, meaning that clicking one tab automatically highlights it and deselects the other tab. The system shall update the list of trip cards instantly when a renter taps either tab, without reloading or refreshing the entire screen.

FR-ACS-TRM-1.3 Vehicle Card Architecture

FR-ACS-TRM-1.3.1 Vehicle Lifecycle Status Badges:

| Trip Status | UI Trip State | Description | Color |
|---|---|---|---|
| Pending Approval | Pending Approval | Booking request is awaiting Host approval. | Light grey background wrapper with dark text |
| Pending Payment | Pending Payment | Booking request is awaiting the renter to pay the bill. | Light grey background wrapper with dark text |
| Check-in | Check-in | Booking has been accepted and is awaiting trip check-in. | Amber/orange background wrapper with dark text |
| In Progress | In Progress | The trip is active and currently in progress. | Bright green background container with white text |
| Check-Out | Check-Out | Booking is awaiting trip check-out. | Blue background container with white text |
| Finished | Finished | Trip has been finished when: The Host confirms the vehicle return. The return confirmation window expires (CMS configurable). | Dark navy background wrapper with white text |

FR-ACS-TRM-1.3.2 Information Ingestion Rows: Each card must render the host’s profile first name, a small circular profile avatar, the combined vehicle identity block ([Make] [Model] · [Year]), and explicit fulfillment timeline limits (Started: [Date/Time] and Ends: [Date/Time]).

## FR-ACS-TRM-2. Trip Records

The system shall display each rental booking as a standalone information card placed neatly within the active tab list view.

FR-ACS-TRM-2.1 Vehicle Lifecycle Status:

The system shall display a bright, color-coded status badge at the top corner of each card to show the renter exactly what stage their trip is in.

FR-ACS-TRM-2.2 Vehicle Identification: The system shall display the vehicle title.

FR-ACS-TRM-2.3 Host Information: The system shall display the host's profile first name alongside a small circular profile photo thumbnail.

FR-ACS-TRM-2.4 Time and Date Schedules:

The system shall provide an interactive action link control anchor labeled exactly "Contact Support".

The system shall explicitly display the fulfillment timeline limits for the booking (e.g., Started: [Date/Time] and Ends: [Date/Time])

FR-ACS-TRM-2.5 Communication Action:

The system shall provide an interactive action link control anchor to facilitate communication.

Display Rule: If the trip status is "In Progress", the anchor shall be labeled exactly "Contact Support".

Action - Contact Support: Tapping this anchor shall navigate the user directly to the Customer Support/Help Center page.

FR-ACS-TRM-2.6 Primary Action Trigger):

The system shall display a dynamic action button that matches the trip's urgency (FR-ACS-TRM-3)

## FR-ACS-TRM-3. Record Action

FR-ACS-TRM-3.1 Status: Pending Approval (Awaiting Host Approval)

The vehicle shall be temporarily reserved and unavailable for other bookings until the booking request is approved or cancelled.

The system shall display a "Cancel Booking" action.

Clicking "Cancel Booking" shall display a confirmation dialog followed to the Renter Cancellation.

FR-ACS-TRM-3.2 Status: Pending Payment (Awaiting Renter Payment)

The vehicle shall remain temporarily reserved until the payment is completed or the booking is cancelled.

The system shall display the following actions:

"Pay Now"

"Cancel Booking"

FR-ACS-TRM-3.2.1 Clicking "Cancel Booking" shall display a confirmation dialog followed to the Renter Cancellation.

FR-ACS-TRM-3.2.2 Clicking "Pay Now" shall navigate the renter to the trip pending screen (FR-ACS-TRD-2.2) to complete the booking payment.

FR-ACS-TRM-3.3 Phase: Check-in

The system shall display the following actions:

"Cancel Booking"

"Upload check in photos”

FR-ACS-TRM-3.3.1 The "Cancel Booking" action action shall remain available until the renter completes the trip check-in.

Clicking "Cancel Booking" shall display a confirmation dialog followed to the Renter Cancellation.

FR-ACS-TRM-3.3.2 The "Upload check in photos" action shall become available from 30 minutes before the scheduled trip starts until 2 hours after.

Clicking "Upload check in photos" shall navigate the renter to the trip check-in screen (FR-ACS-TRD-2.2.3) to enter the starting odometer and upload the required vehicle photos.

FR-ACS-TRM-3.4 Phase: In-Progress

Triggered immediately upon successful completion of the pre-trip check-in checklist.

The system displays a "Contact Support" button.

Clicking "Contact Support" shall display the available customer support channels.

FR-ACS-TRM-3.5 Phase: Check-out.

The system shall change the trip status from “In Progress” to “Check-out” starting 30 minutes before the scheduled trip end time.

The system shall display a "Upload check out photos" action.

Clicking "Check Out" shall navigate the renter to the Check-out screen (FR-ACS-TRD-2.4.3)to upload the required vehicle return photos and enter the ending odometer.

FR-ACS-TRM-3.6 Phase: Finished

The trip status shall change from Check-out to Finished immediately after the renter successfully submits the check-out information.

# Summary Table

Record Actions:

| Trip Status | Available Action(s) | Result |
|---|---|---|
| Pending Approval | Cancel Booking | DIsplays confirmation modal followed to the Renter Cancellation |
| Pending Payment | Cancel Pay Now | Displays confirmation modal followed to the Renter Cancellation Pay Now redirects the renter to the FR-ACS-TRD-2.2 |
| Check-in | Cancel Booking Upload Check-in Photos | DIsplays confirmation modal followed to the Renter Cancellation Opens the Check-in page to upload handover photos and submit the starting odometer reading in the FR-ACS-TRD-2.2.3 |
| In Progress | Contact Support | Opens the Customer Support page for assistance during the trip. |
| Check-out | Upload Check-out Photos | Opens the Check-out page to upload return photos and submit the ending odometer reading in the FR-ACS-TRD-2.4.3 |
| Finished | N/A | N/A |

# ✅ Trip Details

# Software Requirements Specification: Renter Trip Management - Trip Details

The Trip Details view acts as an exhaustive operational sub-ledger layout invoked when a user clicks an individual trip card. It captures granular data uploads, runs real-time input parameter validation checks, and enforces terminal checkout state boundaries.

| Attribute | Details |
|---|---|
| Actor | Renter |
| Trigger | The system shall render the trip details interface when the renter triggers: Clicking a trip card in the Trip Management view. |

## FR-ACS-TRD-1 Trip Details Screen

FR-ACS-TRD-1.1 Header

FR-ACS-TRD-1.1.1 Back Navigation

The system shall display a Back button in the top-left corner of the header. Tapping the Back button shall navigate the user back to the Trip Management screen while preserving the previous list state.

FR-ACS-TRD-1.1.2 Horizontal Milestone Progress Tracker

FR-ACS-TRD-1.1.2.1 The system shall display a horizontal milestone progress tracker at the top of the "Trip Details" screen only for bookings in active lifecycle statuses.

The progress tracker shall display the following status nodes in order:

1. Pending

2. Check-in

3. In Progress

4. Check-Out

5. Finished

The system shall display the corresponding instruction banner based on the current trip status.

FR-ACS-TRD-1.1.2.2

For terminated bookings (e.g., Approval Rejected, Renter Cancelled, Host Cancelled, Approval Expired, Payment Failed, Payment Expired), the system shall hide the progress tracker and display the corresponding Trip Status Header instead, following the table:

| Trip Status | Header | Message |
|---|---|---|
| Approval Rejected | ❌ Booking Rejected | Your booking request was not approved by the host. |
| Renter Cancelled | 🚫 Booking Cancelled | You have cancelled this booking. Any applicable refund will be processed according to the cancellation policy. |
| Host Cancelled | 🚫 Booking Cancelled | The host has cancelled this booking. Any applicable refund will be processed according to the cancellation policy. |
| Approval Expired | ⏰ Approval Expired | This booking request has expired because it was not approved within the required time. |
| Payment Failed | 💳 Payment Failed | You have reached the maximum of 3 payment attempts. This booking has been cancelled. |
| Payment Expired | ⏰ Payment Expired | The payment window has expired. This booking has been cancelled. |

FR-ACS-TRD-1.2 Trip Details

FR-ACS-TRD-1.2.1 Vehicle Information

FR-ACS-TRD-1.2.1.1 Asset Identity

The layout header shall display the vehicle make, model, and manufacturing year ([Make] + [Model] - [Year]) accompanied by vehicle configuration tags (e.g., Fuel Type, Seats, Transmission).

Asset Identity The layout header shall display the vehicle make, model, and manufacturing year ([Make] + [Model] - [Year]) accompanied by vehicle configuration tags (e.g., Fuel Type, Seats, Transmission).

Configuration Tags Null-Handling Rule: If any vehicle configuration tag value evaluates to null, undefined, N/A, or an empty string within the database payload (e.g., an Electric Vehicle lacking a transmission property), the system shall completely suppress and hide that specific tag badge. The UI shall strictly NOT render an empty badge or display systemic fallback strings like "null" or "undefined". Adjacent tags shall shift dynamically leftward to close any layout gaps and maintain UI symmetry.

A scrollable media carousel displaying uploaded vehicle photography must feature a responsive overlay selector link labeled "View All [X]".

Media Carousel & "View All" Constraints: A scrollable media carousel displaying uploaded vehicle photography must feature a responsive overlay selector link labeled "View All [X]".

Value Definition: The [X] variable strictly represents the total numeric count of valid, successfully uploaded photo assets for the vehicle (Maximum 10 photos, per FR-ACS-UPL-4.2). Videos are not supported.

Standard Display Rule (2 to 10 Images): If the vehicle record contains between 2 and 10 valid images, the system shall display the fully functional interactive media carousel and the “View All [X]” link, where [X] is the exact total number of valid images.

Single Image Rule (1 Image): If the vehicle record contains exactly 1 valid image, the system shall render the image as a static display container (completely disabling carousel swiping/scrolling functions) and completely suppress the "View All [X]" overlay link to prevent redundant interactions.

Zero Image Fallback (0 Images / Empty State): If the database query returns exactly 0 valid images for the vehicle (e.g., incomplete legacy data), which is distinct from a network/API load failure, the system shall strictly NOT render an empty carousel. Instead, the system shall render a single, non-interactive static image container displaying a standardized system illustration placeholder asset (clean vector car silhouette) labeled exactly: "No image available". The "View All" link shall be completely hidden.

FR-ACS-TRD-1.2.1.2 Feature Matrix Grid: The "Feature Matrix Grid" maps directly to the master vehicle asset record.

The system shall fetch the active configuration schema from the CMS backend defining the valid utility class groups dynamically. The interface shall iterate through the asset's feature payload stream, matching active feature tokens against these CMS-configured utility classes, and render them dynamically as uniform inline bullet points with localized text string parameters.

If custom host features exist in the data payload, the system shall dynamically append a separate, uniform group container directly below the CMS-configured blocks, capped with a standardized localized header reading exactly: "Host Custom Features".

FR-ACS-TRD-1.2.1.3 Vehicle Media Load Failure (Partial vs. Full Resolution): The system shall distinctly handle complete network payload failures versus individual asset resolution errors to maximize UI availability.

Full-Payload Failure (Global Error): If a network or repository error prevents the entire vehicle media payload array from loading, the image carousel component shall cease asset loop cycles, render a desaturated fallback card containing a systemic error icon, and display an inline warning label reading exactly: "Failed to load vehicle media. Please refresh."

Partial-Item Failure (Local Fallback): If the initial payload array resolves but a specific individual image asset fails to load (e.g., broken CDN link, 404 exception), the carousel component shall remain fully interactive and functional for all successfully loaded assets. The system shall replace strictly the failed image slide with a localized placeholder graphic (e.g., a grey card with a broken-image icon) to prevent empty/blank slides from rendering within the active loop.

FR-ACS-TRD-1.2.1.4 If Host Custom Features or a specific CMS-configured feature utility class evaluates to containing zero active features, the system shall dynamically suppress both the blank feature badges and the dynamically generated group header category container. It shall not render an empty layout shell on the viewport.

FR-ACS-TRD-1.2.2 Host Information

FR-ACS-TRD-1.2.2.1 The system shall compile and render a dedicated host profile dashboard card component.

The system shall display the host name.

The system shall provide a primary action button labeled exactly "Contact Host" inside the host profile card row.

Clicking the "Contact Host" shall open a modal pop-up and display the host's verified phone number and direct email address.

FR-ACS-TRD-1.2.2.2 If a network timeout, repository failure, or data exception occurs where the host identity record is not found, has been deactivated, or fails to resolve during profile execution:

The interface shall suppress empty communication rows, replace the host's custom profile avatar element with a hardcoded desaturated system user skeleton silhouette graphic, and overwrite the identity text header with a standardized security placeholder label reading exactly: "Unavailable Host Profile".

The "Contact Host" primary action button shall transition automatically into a disabled, unclickable visual state, throwing an inline localized low-emphasis warning indicator reading: "Host metrics temporarily unreachable. Action suspended."

FR-ACS-TRD-1.2.3 Trip Summary

The system shall render a persistent "Trip Summary" container card on the screen layout to display pricing and routing summaries.

FR-ACS-TRD-1.2.3.1 Renders a clean structural grouping displaying the precise fulfillment rules of the active transaction instance:

Pickup & Return Row (Same-Location Constraint): Specifies the designated transfer facility coordinates. In Phase 1 (MVP), the platform strictly does not support one-way rentals. The Return location must always be identically matched to the selected Pickup location. Therefore, the system shall render this as a single unified data row displaying the confirmed address (and any associated pickup fee, if applicable).

Dates Row (Timezone & DST Constraints): Reflects explicit timeline boundaries detailing calendar days alongside precise hour check-in and check-out targets.

Timezone Anchor & Display Rule: All dates and times across the trip summary UI shall be strictly formatted and displayed in the local timezone of the vehicle's confirmed Pickup Location, regardless of the user's current device or browser timezone. To prevent ambiguity, the system shall explicitly append the localized timezone abbreviation or UTC offset to the UI string (e.g., Oct 12, 10:00 AM PDT - Oct 15, 10:00 AM PDT).

Daylight Saving Time (DST) Transition Rule: To prevent billing anomalies and scheduling overlaps during DST shifts (e.g., "Spring Forward" or "Fall Back"), the underlying rental duration calculation, pricing ledger, and grace period engines shall compute elapsed time strictly utilizing absolute UTC timestamps (Epoch time). Local time display shifts caused by DST transitions shall strictly NOT alter the absolute 24-hour elapsed billing cycle logic.

FR-ACS-TRD-1.2.3.2 Financial Ledger Execution (Renter-side): The financial ledger block shall programmatically compile and display an itemized, line-by-line breakdown strictly mirroring the Renter Checkout pricing structure explicitly defined in FR-ACS-CKO-3.3.2. The ledger must specifically itemize:

Base Trip Fee

Platform Service Fee

Pickup Fee

Tax

Terminal Total (Total Trip Cost)

The summation of all active itemized rows must compile directly above a visually highlighted Total (USD) currency field.

FR-ACS-TRD-1.2.3.3 Trip Ledger Data Missing/Load Failure: If the financial record fails to resolve or encounters a loading error during runtime compilation, the system shall block the ledger fields from rendering an inaccurate balance. The ledger card container shall project an isolated error block reading exactly: "Error compiling financial overview." accompanied by a "Retry" action link/button.

Retry Behavior: Clicking "Retry" shall trigger a targeted asynchronous request to refetch the financial payload without refreshing the entire page.

Action Panel Partial Freeze Matrix: The system shall evaluate the financial dependency of the active primary actions and enforce a partial freeze to prevent operational blocking:

Disabled (Financially Dependent): The "Pay Now" action (in the Pending Payment phase) shall be strictly locked and disabled, as the renter cannot authorize a payment without validating the itemized total.

Enabled (Operationally Independent): All non-financial operational actions shall remain fully interactive, including: "Cancel Booking", "Upload Check-in Photos", "Upload Check-out Photos", "Contact Support", and "Rebook the vehicle".

FR-ACS-TRD-1.2.3.4 Payment Method

The system shall display the payment method below the financial summary.

For bookings in Pending Approval and Pending Payment statuses, the system shall display the payment method currently selected for the booking.

For bookings with a successful payment, the system shall display the payment method used to complete the booking payment.

The payment method section shall display:

Card brand (e.g., Visa, Mastercard).

Masked card number showing only the last four digits.

The payment status badge shall be displayed based on the booking status as follows:

Selected: The payment method has been selected for the booking, but payment has not yet been initiated.

Awaiting Payment: The booking is waiting for payment.

Paid: The booking payment has been successfully completed.

Failed: The booking has reached the maximum number of payment attempts.

Expired: The payment window has expired before payment was completed.

## FR-ACS-TRD-2 Status-Driven Action Layout

The primary operation buttons and informational instruction banners change layout states status:

FR-ACS-TRD-2.1 State A — Awaiting Host Approval

Instruction Banner: Display the text message exactly as "Awaiting Host Approval: The host has [HH:MM] left to accept your booking request."

The system shall display a real-time countdown timer for booking requests requiring host approval.

The timer shall be based on the response window defined in FR-ACS-HBM-1.3.2. The timer shall update continuously and display the remaining hours and minutes until the booking request expires.

The actions panel shall display a "Cancel Booking" button:

Clicking “Cancel Booking” shall display a confirmation modal followed in the Renter Cancellation Feature

Upon the Host taking action on the booking request, the trip status shall be updated according to the booking request outcome defined in FR-ACS-HBM-1.3 Booking Action.

Host Response:

If the Host rejects the booking request, the booking status shall transition to Approval Rejected.

If the Host does not respond before the approval window expires, the booking status shall transition to Approval Expired.

If the Host accepts the booking request, the booking status shall transition to Pending Payment while remaining in the Pending milestone.

FR-ACS-TRD-2.2: State B — Awaiting Renter Payment

FR-ACS-TRD-2.2.1 Title Header Component: The upper workspace header text dynamically updates to display precisely: "Complete Your Payment".

The grey panel is destroyed and replaced with a high-visibility, soft green host approval confirmation alert block wrapping two distinct text rows:

Header Alert: "Your request has been approved by the Host!"

Invoice Expiry Timer: "Please complete payment within [HH:MM:SS] to finalize your booking." The countdown tracks the hard systemic checkout window fetched from CMS variables before releasing the listing back to the public domain.

FR-ACS-TRD-2.2.2 Pay Action

When the renter taps "Pay Now", the system shall display a payment method selection modal.

FR-ACS-TRD-2.2.2.1 Payment Method Display

The system shall retrieve and display all payment methods linked to the renter's account.

If no payment method exists:

Display the message: "No payment method added."

Display a primary button labeled "Manage Payment Methods".

Clicking the button shall launch the Stripe payment method management flow.

If one or more payment methods exist:

The modal shall display each payment method including:

Card brand (e.g., Visa, Mastercard, American Express)

Masked card number (e.g., Visa •••• 1234)

Green verified checkmark (✓)

Radio button indicating the currently selected payment method

Only one payment method may be selected at a time.

FR-ACS-TRD-2.2.2.2 Manage Payment Methods

The modal shall display a "Manage in Stripe" action.

Clicking "Manage in Stripe" shall launch the Stripe Customer payment method management flow.

The system shall not provide manual input fields for card information or bank account information. All payment method management shall be handled exclusively by Stripe.

Upon successful completion, the system shall refresh the payment method list and display any newly added or updated payment methods.

If the Stripe flow is cancelled or fails, the system shall:

Display the message: "Unable to update your payment methods. Please try again."

Keep the existing payment method list unchanged.

FR-ACS-TRD-2.2.2.3 Payment Method Selection

The renter may select any available payment method.

Selecting a payment method shall:

Update the selected radio button.

Deselect the previously selected payment method.

FR-ACS-TRD-2.2.2.4 Payment Constraints

Only payment methods that support Stripe off-session charging and pre-authorizations shall be available for selection.

Payment methods that do not satisfy these requirements shall not be displayed in the selection list.

FR-ACS-TRD-2.2.2.5 Confirm Payment

The "Confirm Payment" button shall become enabled once a valid payment method is selected.

Clicking "Confirm Payment" shall initiate the payment process for the current booking using the selected payment method.

Anti-Double Submit: Upon clicking, the system shall immediately transition the "Confirm Payment" button into a disabled, non-interactive state and display a loading indicator (e.g., a spinner with "Processing..."). This strictly prevents duplicate payment payloads from being submitted while the transaction is resolving.

FR-ACS-TRD-2.2.3 Payment Result

If payment is successfully completed before the payment window expires, the system shall officially record the transaction as a "Successful Booking" (Confirmed), and the booking status shall transition to Check-in. This timestamp serves as the anchor for all cancellation and grace-period calculations.

If payment fails or the payment window expires before successful payment, the booking status shall automatically be updated to Payment Failed, and the temporary reservation shall be released.

FR-ACS-TRD-2.3 Check-in

FR-ACS-TRD-2.3.1 For trips with status “confirmed”, the system shall automatically update the trip state to Check-In.

FR-ACS-TRD-2.3.2 Cancellation Action The system shall display the action button reading exactly "Cancel Booking" to allow the renter to cancel the booking.

Clicking “Cancel Booking” system shall apply late cancellation rules if the renter attempts to back out within 24 hours of the trip start, followed to the Renter Cancellation Feature

FR-ACS-TRD-2.3.3 Check-in actions: 30 minutes before the scheduled trip start time, the system shall display and enable the check-in actions "Upload Check-in Photos" to allow the renter to open their camera module or upload file/images from their device.

Clicking the button “Upload Check-in Photos” shall open a modal heading “Rental Handover”:

The system shall require the renter to input the starting mileage and upload condition photos before the digital car keys are officially released.

A drag-and-drop media container bounded by a dashed border line for uploading physical vehicle photos. It shall maintain a real-time upper status counter string reading exactly "Uploaded: 0 / 15 maximum.

As files are ingested, the system shall dynamically populate a horizontal row of successfully uploaded photo thumbnails directly below the upload drop-zone wrapper.

For every successfully uploaded photo rendered within the preview rows, the system shall overlay a clickable "X" icon badge in the top-right corner of the image slot. Tapping this "X" control shall instantly purge the file from the local cache array, free up the slot, and decrement the live status counter by exactly 1.

A numeric input form field row shall display, labeled "Enter Mileage".

The primary continuation control row button "Submit" shall initialize in a completely disabled state until both of the following distinct variables are successfully captured:

Photo Count Check: The uploaded photo array satisfies a strict programmatic validation threshold requiring a minimum of 5 photos and a maximum of 15 photos. Every individual image file must strictly be in .jpg or .png format and must not exceed a maximum data size of 10MB.

Odometer Entry Check: The odometer text input field contains a valid, non-zero numeric string integer.

Upon the renter successfully clicking the validated "Submit” button, the system shall

Execute a data payload commit

Update trip status into In-Progress

Route the user to the In-Progress State screen.

Media EXIF & Authenticity Validation: Upon photo upload, the system shall automatically extract and record the EXIF metadata (Timestamp and GPS coordinates) from each image file. The system shall validate that the photo's timestamp aligns with the active check-in/check-out window and the GPS coordinates match the designated pickup/return location.

Media Rendering & Mobile Viewport Constraint: As files are ingested, the system shall dynamically populate a responsive, auto-wrapping thumbnail grid (flex-layout) directly below the upload drop-zone wrapper.

Auto-Layout Rule: The system shall strictly NOT force a rigid horizontal row. The grid must automatically scale, resize, and wrap thumbnail elements to securely fit the user's active device viewport width (preventing horizontal overflow on mobile browsers).

Mobile Device Integration: When accessed via a mobile web browser or in-app webview, tapping the upload dropzone must natively invoke the mobile operating system's default camera interface and local media gallery selector to ensure a seamless "snap-and-upload" experience.

FR-ACS-TRD-2.4  In Progress

FR-ACS-TRD-2.4.1 Banner Text: "Trip Is Active: Drive safely! Your vehicle return is scheduled for [End Date & Time]."

FR-ACS-TRD-2.4.2 The system shall completely remove two action buttons "Cancel the booking” and “Upload check in photos”.

FR-ACS-TRD-2.4.3 The system shall turn the entire Trip Details page into a read-only screen, locking down all historical check-in photo grids so they cannot be edited or deleted.

FR-ACS-TRD-2.4.4 The system shall display the primary action buttons with a single button labeled exactly "Contact FR-ACS-TRD-2.4.3 Support" to help renters report accidents or breakdown issues instantly.

FR-ACS-TRD-2.5 Check-out

FR-ACS-TRD-2.5.1 The system shall activate the trip state into Check-out exactly 30 minutes before the scheduled trip return time arrives.

FR-ACS-TRD-2.5.2 Instruction Banner: The system shall show the text message exactly as: "Action Required: End-of-Trip Checklist. Please log the final car mileage and upload your closing return photos to complete your checkout."

FR-ACS-TRD-2.5.3 The system shall display the primary action button reading exactly "Upload check out photos" to allow the renter to open their camera module or upload file/images from their device.

Clicking the button “Upload Check-out Photos” shall open a pop-up to allow renters to submit checkout condition photos.

The system shall require the renter to input the finished mileage and upload condition photos before the digital car keys are officially returned.

A drag-and-drop media container bounded by a dashed border line for uploading physical vehicle photos. It shall maintain a real-time upper status counter string reading exactly "Uploaded: 0 / 15 maximum”.

As files are ingested, the system shall dynamically populate a horizontal row of successfully uploaded photo thumbnails directly below the upload drop-zone wrapper.

For every successfully uploaded photo rendered within the preview rows, the system shall overlay a clickable "X" icon badge in the top-right corner of the image slot. Tapping this "X" control shall instantly purge the file from the local cache array, free up the slot, and decrement the live status counter by exactly 1.

A numeric input form field row shall display, labeled "Enter Mileage".

The primary continuation control row button "Submit" shall initialize in a completely disabled state until both of the following distinct variables are successfully captured:

Photo Count Check: The uploaded photo array satisfies a strict programmatic validation threshold requiring a minimum of 5 photos and a maximum of 15 photos. Every individual image file must strictly be in .jpg or .png format and must not exceed a maximum data size of 10MB.

Odometer Entry Check:

The odometer text input field must contain a valid, non-zero numeric string

The system shall execute a logical comparison validation trigger ensuring the entered value is not less than the initial check-in odometer value; if the entered value is lower, the system shall block submission, flag the input row in an error state, and display a validation alert.

Sanity-Check Rule: To prevent typographical errors, if the entered check-out value exceeds the check-in value by more than a specific threshold per calculated rental day (default: 1,500 miles/day, configurable via the CMS), the system shall trigger a soft warning confirmation prompt overlay reading exactly: "The entered mileage seems unusually high. Please verify your input before submitting." The renter may confirm to proceed or cancel to edit the value.

Media EXIF & Authenticity Validation: Upon photo upload, the system shall automatically extract and record the EXIF metadata (Timestamp and GPS coordinates) from each image file. The system shall validate that the photo's timestamp aligns with the active check-in/check-out window and the GPS coordinates match the designated pickup/return location.

Media Rendering & Mobile Viewport Constraint: As files are ingested, the system shall dynamically populate a responsive, auto-wrapping thumbnail grid (flex-layout) directly below the upload drop-zone wrapper.

Auto-Layout Rule: The system shall strictly NOT force a rigid horizontal row. The grid must automatically scale, resize, and wrap thumbnail elements to securely fit the user's active device viewport width (preventing horizontal overflow on mobile browsers).

Mobile Device Integration: When accessed via a mobile web browser or in-app webview, tapping the upload dropzone must natively invoke the mobile operating system's default camera interface and local media gallery selector to ensure a seamless "snap-and-upload" experience.

FR-ACS-TRD-2.5.4 Upon the renter successfully clicking the validated "Submit" button, the system shall automatically be updated to Finished.

FR-ACS-TRD-2.5.5 Late Return & Auto-Extend Rule: If the renter fails to complete the Check-out process (uploading photos and odometer reading) within the 2-hour grace period following the scheduled trip end time, the system shall automatically trigger the Late Return Auto-Extend protocol (Rule R101).

Auto-Extend Billing: The system shall automatically extend the booking duration and calculate additional time-based charges for the renter based on the strict 24-hour billing cycle rule.

Late Penalty Fee: In addition to the extended time-based charge, the system shall automatically apply a fixed $100 inconvenience fee to the renter's billing invoice for the late return.

Notification Trigger: The system shall instantly dispatch an automated notification to both the Renter and the Host informing them of the late return status and the applied extension charges.

Auto-Extend Ceiling & Vehicle Loss Escalation: The system shall cap the auto-extend billing at a maximum of 24 hours (1 cycle). If the vehicle is still not returned after this 24-hour extension without host communication, the system shall halt further auto-extensions and immediately escalate the trip to a Vehicle Loss case (Dispute Type 3) for Admin and Authority intervention

Upcoming Booking Collision Check: Before triggering the auto-extend, the system shall check the vehicle's availability calendar. If the 24-hour extension overlaps with another confirmed upcoming booking, the system shall immediately dispatch a high-priority "Schedule Conflict" alert to the Admin/Support team to preemptively re-accommodate the next renter.

FR-ACS-TRD-2.6 Finished

Once the trip reaches Finished status, the system shall:

Display the message: "Trip Completed: Thank you!"

Disable all trip operational actions.

Display a primary action button labeled "Rebook the vehicle".

Clicking "Rebook the vehicle" shall redirect the renter to the vehicle listing detail page.

If the vehicle listing is no longer available, unpublished, or removed, the system shall display the message: "Sorry, this vehicle is no longer available." and a button to Return to Homepage.

A "Return to Homepage" button shall be displayed.

Navigation Constraints

Users shall only be able to access the current phase and any completed phases.

Future phases shall remain disabled until the required transition condition is satisfied.

If the booking is terminated during Pending Host Approval or Waiting for Payment, all remaining phases shall remain disabled and non-clickable.

Once the booking reaches Finished, no further phase transitions shall be permitted.

# Summary Table:

Trip Actions and Availability

The Trip Details screen shall display and navigate between trip phases according to the following transition rules:

| Trip Status | Progress Tracker | Available Action(s) | Availability / Condition | Result |
|---|---|---|---|---|
| Pending Approval | Show | Cancel Booking | Available while the booking is awaiting host approval. Refunds shall be processed according to the platform's cancellation policy. | Navigates to the Renter Cancellation flow. |
| Pending Payment | Show | Pay Now | Available while the booking is awaiting payment | Navigates to the payment flow. |
|  | Show | Cancel Booking | Available while the booking is awaiting payment. Refunds shall be processed according to the platform's cancellation policy. | Navigates to the Renter Cancellation flow. |
| Check-in | Show | Upload Check-in Photos | Available from 30 minutes before the scheduled trip start time until check-in is successfully completed. | Navigates to the Check-in flow. |
|  |  | Cancel Booking | Available until the renter completes the check-in. Refunds shall be processed according to the platform's cancellation policy. | Navigates to the Renter Cancellation flow. |
| In Progress | Show | Contact Support | Available throughout the trip. | Navigates to the Customer Support page. |
| Check-out | Show | Upload Check-out Photos | Available from 30 minutes before the scheduled trip end time until 2 hours after the scheduled trip end time. If not completed within the grace period, the system shall automatically extend the booking according to Rule R101 and notify both parties. | Navigates to the Check-out flow. |
| Finished | Show | No actions available | Available after the trip is completed | Displays the completed trip details |
| Approval Rejected | Hide | No actions available | Booking is rejected by the host. | Displays the corresponding Trip Status Header |
| Renter Cancelled | Hide | No actions available | Booking is cancelled by the renter. | Displays the corresponding Trip Status Header |
| Host Cancelled | Hide | No actions available | Booking is cancelled by the host. | Displays the corresponding Trip Status Header |
| Approval Expired | Hide | No actions available | Host approval window expires. | Displays the corresponding Trip Status Header |
| Payment Failed | Hide | No actions available | The booking has reached the maximum of 3 payment attempts | Displays the corresponding Trip Status Header |
| Payment Expired | Hide | No actions available | The payment window has expired before payment was completed | Displays the corresponding Trip Status Header |

# ✅ Renter Cancellation

# Software Requirements Specification: Renter Cancellation

The Renter Cancellation feature allows the renter to self-initiate a booking cancellation directly from the trip details interface. Upon execution, it dynamically opens a cancellation summary modal detailing any applicable fees based on a 24-hour pre-trip threshold, presents a clear financial breakdown of the estimated refund, and handles post-cancellation status routing upon user confirmation.

| Attribute | Details |
|---|---|
| Actor | Renter |
| Trigger | The system shall render the trip details interface when the renter triggers: Clicking the "Cancel the booking" control element within the active Trip Details workspace. |

### FR-ACS-RCL-1 Cancellation Policy

FR-ACS-RCL-1.1 State-Based Cancellation Windows: The system shall determine cancellation fee eligibility and refund authorization based on the active state of the booking lifecycle at the time the renter triggers the cancellation:

| Cancellation Window | Rental Fee + Pickup Fee | Trip Fee | Taxes |
|---|---|---|---|
| Within 1 hour of booking (Free-look / Grace Period) - Note: This rule strictly overrides all other penalty timeframes. | 100% refunded | 100% refunded | 100% refunded |
| More than 48 hours before the trip starts | 100% refunded | 50% retained by the platform | 100% refunded |
| 24–48 hours before the trip starts | 50% refunded | Non-refundable | Refunded on the refunded portion |
| Less than 24 hours before the trip starts (including up to 2 hours after the scheduled pickup time) | No refund | Non-refundable | Refunded on the refunded portion |
| No-show (more than 1 hour after the scheduled pickup time without contacting the host) | No refund | Non-refundable | No refund |

Definition of "Booking Successful" / "Time of Booking": For the purpose of calculating the 1-hour free-look grace period, a booking is strictly defined as "successful" at the exact timestamp when the renter completes the payment and the trip transitions to the Check-in state.

FR-ACS-RCL-1.2 Confirmation:

FR-ACS-RCL-1.2.1 Upon clicking the "Cancel the booking" trigger, the system shall render a modal popup overlay containing a dynamic, context-aware alert notice box configured as follows:

Scenario A (Within 24 Hours / Late Window): The alert box shall render as an amber/red warning state and display exactly: "Because you are canceling within 24 hours of your trip, a [$ amount] cancellation fee will be deducted from your refund."

Scenario B (More than 24 Hours / Free Window & Pending States): The alert box shall render as a neutral/blue informational state and display exactly:"Your booking is not yet confirmed or paid. No charges will be applied, and any temporary authorization holds on your card will be released immediately."

FR-ACS-RCL-1.2.2 Control Options Row: Features two primary interactive elements: a destructive action button reading "Cancel Booking" and a dismiss control button reading "Go Back".

FR-ACS-RCL-1.2.2.1 Clicking the "Cancel Booking" Button

The system shall instantly invoke the back-end payment processing engine to calculate and execute the final refund transaction baseline payload as dictated by FR-ACS-RCL-1.1.

The system shall dismiss the modal overlay viewport wrapper and instantly route the browser view to the finished phase success confirmation screen.

FR-ACS-RCL-1.2.2.2 Clicking the "Go Back" Button

The system shall immediately close and terminate the confirmation modal popup overlay.

The system shall reverse any temporary UI state changes and return the user safely to the active Trip Details workspace without committing any data mutations, changing trip statuses, or processing financial penalties.

FR-ACS-RCL-1.3 Post-Cancellation View State Routing:

Upon the user clicking the verified "Cancel Booking" button within the modal, the system shall process the transaction cancellation on the back-end and instantly route the browser view to a centralized confirmation screen displaying:

An absolute center-aligned blue verification checkmark asset.

A primary title header reading exactly "Booking Cancelled".

A secondary confirmation description stating exactly: "Your trip has been successfully cancelled. Details regarding your cancellation and refund status will be sent to your email address shortly.

Navigation Options: Provides dual path redirect controls labeled precisely "Back to Trip Management" and "Book Another Trip".

Host Notification Trigger: Simultaneously with the cancellation commit, the backend system shall instantly dispatch an automated push notification and email to the Host. The alert must explicitly state that the renter has cancelled the booking, outline any applicable host payout share (based on the active cancellation timeframe penalty), and confirm that the vehicle's calendar inventory dates have been automatically unblocked and returned to public availability.

### FR-ACS-RCL-2 Refund Management

FR-ACS-RCL-2.1 Automated Payment Gateway Release: Once the cancellation is committed, the billing engine shall instantly trigger the payment gateway refund protocol, reverting the computed Total Estimated Refund value back to the renter's original payment method.

FR-ACS-RCL-2.2 Immutable Trip Summary State Modification: Following a successful cancellation commit, the historical view layout for the respective booking card profile shall be locked into an immutable state reflecting:

A high-visibility banner announcement pinned to the top of the interface layout showing exactly: "Trip Cancelled. This trip has been cancelled. A refund of [Amount] has been processed to your original payment method."

A dedicated colored status tag reading exactly "CANCELLED" within the checkout summary card.

A localized button option to instantly re-initialize the rental process reading exactly "Rebook the vehicle".

FR-ACS-RCL-2.3 Stripe Settlement & Refund Duration Logic: The system shall programmatically append an informational notice to both the UI refund ledger and the automated confirmation email detailing standard payment gateway settlement windows:

Processing Timeline: The notice shall communicate that while the refund is initiated instantly by the system, funds typically reflect on the renter’s bank statement within 5 to 10 business days, strictly adhering to standard Stripe processing timelines.

FR-ACS-RCL-2.4  Pre-Authorization Hold Release: If a pre-authorization hold was actively authorized/held on the renter's card for the booking, the system shall handle its reversal based on the active transaction state:

Immediate Authorization Void: Because a cancellation bypasses the vehicle handover entirely, the billing engine shall issue an immediate void request to Stripe for the full pre-authorization hold amount. The system shall notify the renter that this hold will disappear from their pending bank transactions within 3 to 5 business days, depending on their financial institution, without any processing fees applied.

Before Host Accepts: If the renter cancels before the Host accepts, the system shall release the hold instantly, as the booking was never confirmed and no pre-authorization hold was needed.

After Host Accepts: If the renter cancels after the Host accepts, the billing engine shall issue an immediate void request to Stripe for the full pre-authorization hold amount upon cancellation confirmation.

Transparency Requirement (60-second SLA): The system shall strictly dispatch a push notification and email to the renter within 60 seconds of cancellation. The notification must explicitly include the bank-timing disclaimer and state exactly: "Your $X pre-authorization hold has been released. Depending on your bank, funds typically reappear in 1–5 business days."

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Cancellation Modal Alert | Displays a dynamic alert box (Amber/Red for penalty, Blue for full refund) with the exact estimated refund and penalty based on the cancellation timing thresholds. | Clicking "Go Back" immediately terminates the overlay without modifying the database or trip status. |
| Refund Execution | Instantly invokes the payment gateway to revert the computed refund to the renter's original payment method upon confirming "Cancel Booking". | Displays a standard settlement warning that funds typically reflect within 5 to 10 business days depending on the bank. |
| Pre-Authorization Hold Release | Automatically and instantly voids the trip cost pre-authorization hold regardless of the cancellation timing. | Dispatches a mandatory push/email notification within 60 seconds to inform the Renter of the 1-5 business days bank release window. |
| Trip Summary Lock | Following a cancellation, the booking card is locked into an immutable "CANCELLED" state and provides a "Rebook the vehicle" shortcut. | (N/A - Standard read-only historical state). |

# ✅ Host Onboarding

# Software Requirements Specification: Host Onboarding

The Host Onboarding flow allows the system to verify a user's legal identity before granting vehicle listing permissions to ensure marketplace trust and safety.

| Attribute | Details |
|---|---|
| Actor | Renter |
| Trigger | The system shall render Homepage interface when the user triggers Clicking the “Become to Host” button |

## FR-ACS-HOS-1 Personal Information

FR-ACS-HOS-1.1  Initialization State: Upon screen initialization, the system shall fetch the user's profile states (name, photo profile, phone, email, date of birth).

New / Verification Failed: The system shall initialize the Host Onboarding wizard at Step 1 and fetch the user's base profile states (name, photo profile, phone, email, date of birth).

Under Review / Pending Manual Review: The system shall strictly block the creation of a new application, intercept the routing, and redirect the user to the Host Onboarding status tracker (Account Settings) to view their pending status.

Verified: The system shall bypass the onboarding wizard entirely and seamlessly redirect the user directly to the Upload First Listing wizard.

Draft / Incomplete: If the user previously saved and exited without completing the flow, the system shall bypass the initial steps and route the user directly to their furthest unlocked step, pre-populating all historical data.

FR-ACS-HOS-1.2 Loading State: While the API request is pending, the layout row action areas shall display an animated gray skeleton shimmer block. The primary "Continue to Step 2 ➔" button shall remain hard-locked.

FR-ACS-HOS-1.3 Profile Photo Input Component

FR-ACS-HOS-1.3.1 The system provides an interactive upload zone with two action buttons labeled "Upload from Gallery"

Clicking "Take Photo" requests native device camera permissions to capture a live portrait snapshot inline.

Clicking "Upload" launches the local storage file browser directory.

FR-ACS-HOS-1.3.2 Validation Rules

Accepted File Formats: .jpg, .jpeg, .png, .heic`.

Maximum File Weight Ceiling: 5MB.

Error Handling:

Format/Max Size error: "Upload failed. Please check file type/size and try again."

Too small resolution: "The image is too small. Please upload a higher resolution photo."

No face/Blurry error: "No clear face detected or image is too blurry. Please upload a sharp, front-facing selfie."

Image Dimensions: The system shall enforce a minimum image resolution (e.g., 400x400 pixels) to ensure sufficient quality for biometric extraction.

Face & Quality Detection: The system (via client-side logic or integrated KYC provider API such as Stripe Identity) shall analyze the uploaded image to verify the presence of a clear human face.

FR-ACS-HOS-1.4 Identity Details Fields:

Full Name Field: Editable text box displaying the helper placeholder text "Legal name as on ID".

Constraint: Field cannot be left blank, requires an alphabetic string input, and mandates a minimum threshold of more than 2 characters. Failures throw: "Please enter your full legal name as it appears on your ID."

Email Address Field: Standard text field with integrated interactive append button labeled “Send OTP”.

Data Sync Engine: Input rules, format scanning, and 6-digit OTP lifecycles are processed under the FR-ACS-AFM-4 Email Verification Feature.

Upon successful condition within FR-ACS-AFM-4, the system shall automatically return the host to this onboarding overview interface and mutate this checklist row state to a locked, green [VERIFIED] indicator badge.

Date of Birth Field: Launches a native date selector overlay block format (mm/dd/yyyy).

System Constraint: The processing engine calculates host age in real-time. Input is hard-blocked if the computed profile metric falls below  21 years old.

Verified Phone Number Field: Read-only data box pre-populating verified telemetry inherited directly from the user's root account registration layer. Displays a permanent green “Verified” checkmark icon.

FR-ACS-HOS-1.5 Residential Address Input Block

Behavior: Collects physical housing location properties required for banking KYC routing metrics.

Component Fields: Street Address (text input), City (text input), State (dropdown picker choice list), and ZIP (restricted 5-digit numerical code field).

Constraint: Displays a high-visibility structural caution banner: "Please provide a physical residential address for identity verification." P.O. Box matches drop an immediate rejection flag.

FR-ACS-HOS-1.6 Navigation Trigger Gate

Primary button labeled “Continue to Step 2” positioned at the bottom right corner.

The button component remains locked in a grayed-out unclickable state until all mandatory validation rules on Screen 1 parse as true. Clicking it saves the data payload and advances the step indicator element to index 2.

FR-ACS-HOS-1.7 Save & Exit (Draft State):

The system shall display a persistent "Save & Exit" action button in the top navigation header across all onboarding steps.

Clicking this button shall cache all successfully validated inputs into a database draft state, pause the onboarding process, and redirect the user back to the Homepage/Dashboard.

## FR-ACS-HOS-2 Tax Information

FR-ACS-HOS-2.1 SSN / EIN Number Field

The system shall provide a secure input field for entering a 9-digit SSN or EIN.

By default, all entered characters shall be masked (e.g., •••••••••).

The field shall provide a Show/Hide toggle to allow the user to temporarily reveal or conceal the entered value.

The system shall validate that the entered value contains exactly 9 numeric digits before allowing the host to continue.

Copy/Paste Support: The field shall fully support both manual input and copy-paste actions.

Auto-Formatting Rule): The system shall automatically strip standard formatting characters (such as dashes "-" or spaces) inputted or pasted by the user.

Business Validity Rule: After stripping, if the string is exactly 9 digits, the system shall validate it against known invalid/fake patterns (e.g., all zeros "000000000", sequential "123456789", or identical repeated digits "111111111"). If detected, the system shall block the input and display an inline error message: "Invalid SSN/EIN format. Please enter a valid number."

FR-ACS-HOS-2.2 Navigation Trigger Gate

The Continue to Step 3 button shall remain disabled until:

The SSN/EIN passes format validation.

Clicking Continue to Step 3 shall save the entered information and navigate the host to the Payout Setup screen.

## FR-ACS-HOS-3 Payout Setup

Connects the host’s external bank account to their Stripe Connect wallet to receive earnings, utilizing Stripe Financial Connections.

FR-ACS-HOS-3.1 Stripe Connections Gate

The screen shall feature a primary button labeled "Link Bank Account".

Clicking the button shall launch the Stripe Financial Connections modal. The host authenticates directly with their bank to link their account securely.

The system shall not provide manual input fields for "Bank Name", "Routing Number", or "Account Number". All sensitive bank routing data is handled exclusively by Stripe.

Once the Stripe Financial Connections session is successful:

The modal closes and the screen updates to display the linked bank (e.g., "Bank of America •••• 1234") with a green verified checkmark (✅)

Remove the “Link Bank Account" button.

If the Stripe Financial Connections flow fails or no linked bank is successfully linked, the system shall

Display an error message “Unable to link your bank account. Please try again.”

Keep the "Link Bank Account" button enabled.

Allow the host to restart the Stripe Financial Connections flow by clicking "Link Bank Account" again.

Network Loss & State Reconciliation Rule: If the host completes the Stripe linking process but experiences a network interruption before the system receives the callback, the backend shall retain the session reference. Upon the user reconnecting and reloading the Payout Setup screen, the system shall asynchronously re-fetch and reconcile the linking status directly from Stripe.

Success Reconciliation: If Stripe confirms successful linking, the system shall automatically update the database, display the linked bank with a green verified checkmark (✅), enable the "Complete Onboarding" button, and strictly prevent duplicate Stripe sessions or duplicate linked banks. The user shall not be asked to link the account again.

Failure Reconciliation: If Stripe confirms the linking failed, was cancelled, or remains unconfirmed, the system shall maintain the standard failure state, keeping the "Link Bank Account" button available for retry.

FR-ACS-HOS-3.2 Completion Gate

A "Complete Onboarding" button at the bottom of the screen.

The button remains inactive until the bank account linking FR-ACS-HOS-3.2 is successful.

Clicking Complete Onboarding:

The system shall submit the onboarding information, including the host's identity information, residential address, Tax Information (SSN/EIN) to Stripe Identity for verification.

The system shall create a Host Onboarding section in the user's Account Settings page.

The onboarding status shall initially be displayed as Under Review.

The user shall be redirected to the Account Settings page after the submission is completed.

## FR-ACS-HOS-4 Host Onboarding Process

FR-ACS-HOS-4.1 The user shall be able to track the onboarding verification status in the Host Onboarding section of the Account Settings page until the verification process is completed.

FR-ACS-HOS-4.2 Stripe Integration:

If Stripe completes the verification successfully, the onboarding status shall automatically change from Under Review to Verified.

Re-verification Rule): If Stripe requires additional information or the verification fails, the onboarding status shall be updated to Verification Failed. The system shall unlock the flow and prompt the host with a "Retry Verification" button to resubmit their documents.

Retry Limit & Manual Fallback): The host is allowed a maximum of 3 automatic retry attempts. If the 3rd attempt fails, the system shall strictly block further automatic retries, update the status to Pending Manual Review, and route the application to the ArcShare Administrator dashboard for manual validation

FR-ACS-HOS-4.3 The system shall keep the user in the User interface and navigation until the Host Onboarding status is Verified.

Once the Host Onboarding status is Verified, the system shall enable the Host role and display the Host-specific menus and features.

# Summary Table

| Element | Requirement | Error / Fallback Trigger |
|---|---|---|
| Personal Information | Collects the Host's legal name, clear selfie photo, residential address, verified phone/email, and Date of Birth. | Age Restriction: Strictly blocks input if computed age is under 21. Photo Check: Rejects images >5MB or if no clear face is detected. Address Check: Rejects P.O. Box addresses. |
| Tax Information | Requires a valid 9-digit SSN or EIN securely for tax reporting and identity verification. | Format Invalid: Blocks input and displays an error if the string matches fake patterns (e.g., "000000000", "123456789") or lacks exactly 9 digits. |
| Payout Setup | Links the Host's bank account securely via Stripe Financial Connections without manual routing inputs. | Link Failure: Displays "Unable to link your bank account" and keeps the retry button active if the Stripe session is cancelled, fails, or disconnects. |
| Onboarding Verification | Submits the payload to Stripe Identity. If successful, automatically transitions the status to Verified to unlock Host features. | Verification Failed: Prompts the Host to retry (max 3 automatic attempts). On the 3rd failure, strictly flags the account as Pending Manual Review for Admin intervention. |

# ✅ Upload Listing

# Software Requirements Specification: Upload First Listing

The system shall support listing upload for ACShare according to the defined marketplace workflow and access model.

## FR-ACS-UPL-1. Onboarding & Step Tracker

The Host Onboarding Wizard uses a progressive sequence to guide the host through registering a vehicle.

FR-ACS-UPL-1.1: The system shall render a horizontal, step-by-step progress tracking indicator at the top of the interface.

FR-ACS-UPL-1.2: The progress indicator shall contain 8 distinct phases:

VIN & Plate

Documents

Photos

Description

Location

Pricing

Availability

Review

FR-ACS-UPL-1.3: The active step shall be highlighted with a distinctive icon color and a partial blue progress filler line

FR-ACS-UPL-1.4: The header section shall feature the official "ACShare" brand logo on the left, an alert notification icon, a user profile dropdown menu, and a secondary "Save Draft & Exit" action button on the right

## FR-ACS-UPL-2. Vehicle Identification

FR-ACS-UPL-2.1 Vehicle Identification Data:

FR-ACS-UPL-2.1.1 The system shall process an alphanumeric text entry field labeled "Vehicle Identification Number (VIN)".

Must accept exactly seventeen (17) characters.

Normalizes inputs to uppercase.

Strips characters I, O, Q to enforce standard ISO 3779 baseline rules.

The system shall process a mandatory manual text field container labeled "Plate Number" supporting space-trimmed free-text entry parameters.

The system shall process a mandatory manual geographic selection field container labeled "Registration State" structured as a single-choice dropdown selection widget initialized on a default placeholder string exactly reading: "Select State".

FR-ACS-UPL-2.2 Vehicle Details Data:

All Vehicle Details fields are locked automatically upon page initialization until VIN are filled and validated.

|  | Field Label | Type | Control Type | Placeholder Text | Default Value | Input Constraint |
|---|---|---|---|---|---|---|
| 1 | Make |  | Text Input | e.g. Tesla | N/A | Alphanumeric characters |
| 2 | Model |  | Text Input | e.g. Model 3 | N/A | Alphanumeric characters |
| 3 | Trim |  | Text Input | e.g. Long Range | N/A | Alphanumeric characters |
| 4 | Year |  | Text Input | YYYY | N/A | 4-digit numeric year entry |
| 5 | Category |  | Dropdown Menu |  | Select | Single-choice programmatic list |
| 6 | Color |  | Text Input | e.g. White | N/A | Alphanumeric characters |
| 7 | Seats |  | Text Input | e.g. 5 | N/A | Integer value |
| 8 | Transmission |  | Dropdown Menu |  | Select | Single-choice list (e.g., Automatic/Manual) |
| 9 | Range (mi) |  | Text Input | e.g. 4 |  | Numeric value (miles) |
| 10 | Drive Configuration |  | Dropdown Menu |  | Select | Single-choice list (e.g., AWD/FWD/RWD) |
| 11 | Fuel Type |  | Dropdown Menu |  | Select | Single-choice list (e.g., EV/Gasoline/Hybrid) |
| 12 | Odometer (mi) |  | Text Input | Current mileage |  | Numeric integer value |

FR-ACS-UPL-2.3 NHTSA API Integration:

Upon the user inputting a valid, sanitized 17-character VIN into the VIN Input Field, the system shall trigger an asynchronous background POST/GET request to the NHTSA Decoder endpoint. The returned data payload shall populate specific fields while omitting others, as detailed below:

|  | Field Label | Populated by API? | Target UI State on API Success | Target UI State on API Failure / Timeout | Data Normalization Rules |
|---|---|---|---|---|---|
| 1 | Make | Yes | Locked (Read-Only) | Unlocked (Manual Input) | Force .toUpperCase() conversion. |
| 2 | Model | Yes | Locked (Read-Only) | Unlocked (Manual Input) | Force .toUpperCase() conversion. |
| 3 | Trim | Yes | Locked (Read-Only) | Unlocked (Manual Input) | Force .toUpperCase() conversion. |
| 4 | Year | Yes | Locked (Read-Only) | Unlocked (Manual Input) | 4-digit numeric |
| 5 | Category | Yes | Locked (Read-Only) | Unlocked (Manual Input) |  |
| 6 | Color | No | Unlocked (Manual Input) | Unlocked (Manual Input) |  |
| 7 | Seats | No | Unlocked (Manual Input) | Unlocked (Manual Input) | Integer value |
| 8 | Transmission | Yes | Locked (Read-Only) | Unlocked (Manual Input) |  |
| 9 | Range (mi) | No | Unlocked (Manual Input) | Unlocked (Manual Input) | Numeric value (miles) |
| 10 | Drive Configuration | Yes | Locked (Read-Only) | Unlocked (Manual Input) |  |
| 11 | Fuel Type | Yes | Locked (Read-Only) | Unlocked (Manual Input) |  |
| 12 | Odometer (mi) | No | Unlocked (Manual Input) | Unlocked (Manual Input) | Numeric integer value |

FR-ACS-UPL-2.4 Vehicle Age & Mileage Constraints (Insurance Eligibility Gate): To comply with standard platform insurance and liability underwriting guidelines, the system shall enforce strict upper limits on the vehicle's age and mileage during the listing upload process.

FR-ACS-UPL-2.4.1 Age Cap Validation: The system shall programmatically calculate the vehicle's age by subtracting the API-decoded or host-inputted Year from the current calendar year. If the vehicle is strictly older than 12 years, the system shall hard-block the listing progression, flag the Year field, and display a validation error: "Vehicle is not eligible. Cars must be 12 years old or newer to qualify for platform insurance coverage."

FR-ACS-UPL-2.4.2 Mileage Cap Validation: The system shall evaluate the inputted Odometer numeric integer. If the value strictly exceeds 130,000 miles, the system shall hard-block the submission, flag the Odometer field, and display a validation error: "Vehicle is not eligible. The maximum allowed mileage for new listings is 130,000 miles."

## FR-ACS-UPL-3. Vehicle Documents

FR-ACS-UPL-3.1 Vehicle Registration

The system shall provide a dedicated document upload slot for the vehicle's state registration card. The system shall accept a minimum of one and a maximum of two file attachments (.jpg, .jpeg, .png, .pdf) up to 10MB per file.

FR-ACS-UPL-3.2 Vehicle Insurance

The system shall require the host to provide valid insurance metadata accompanied by a document attachment.

FR-ACS-UPL-3.2.1 Document Upload: The host must upload a single (1) copy of the insurance card or policy declaration page.

FR-ACS-UPL-3.2.2 Policy Number: The system shall provide an alphanumeric text box labeled "Policy Number".

FR-ACS-UPL-3.2.3 Expiration Date: The system shall provide a calendar date-picker widget labeled "Expires On". The UI framework shall disable all past and current dates, strictly permitting the selection of future dates only.

## FR-ACS-UPL-4. Vehicle Photos

FR-ACS-UPL-4.1 The system renders an interactive drag-and-drop zone allowing the user to select media components from their local device memory.

FR-ACS-UPL-4.2 The interface rules strictly limit uploads to a maximum of ten individual files per vehicle. The background system must run automated checks rejecting files exceeding a maximum constraint threshold of 10MB per image, enforcing accepted formats exclusively to .jpg, .jpeg, and .png patterns.

## FR-ACS-UPL-5. Vehicle Description

FR-ACS-UPL-5.1 Automated Default Title

Upon loading the Description phase, the system shall programmatically generate a default string placeholder for the "Vehicle Title" field using data fields captured during the VIN decoding phase (FR-ACS-UPL-2), following the explicit syntax: [Make] [Model].

FR-ACS-UPL-5.2 The system exposes a large rich-text description area labeled "Vehicle Description" tracking character accumulation inline, enforcing a hard upper constraint ceiling at exactly 0/1000 characters.

FR-ACS-UPL-5.3 The frontend shall dynamically render categorized, binary selection chips using a payload fetched from the CMS. The default database taxonomy includes:

Technology: Apple CarPlay+, Android Auto+, Bluetooth, GPS Navigation+, Dashcam, Keyless Entry+.

Comfort & Convenience: Heated Seats, Sunroof+, Leather Seats.

Performance & Utility: All Wheel Drive, Tow Hitch+, Bike Rack+.

FR-ACS-UPL-5.4 The system shall provide an open-ended text input block with a "+ Add Custom Feature" button.

Clicking the “Add Custom Feature” button injects the user's custom string into the listing feature as a new tag asset.

This custom string asset shall be stored exclusively within that specific vehicle's listing ID record; it shall not be saved, submitted, or appended to the CMS taxonomy database database row.

## FR-ACS-UPL-6. Vehicle Locations

FR-ACS-UPL-6.1 The module maps real-time geo-coordinates via an interactive map view panel and features an open search text bar labeled "Search for an address" alongside an explicit mapping control button labeled "+ Add Location".

FR-ACS-UPL-6.2 For every specific pickup hub added (such as a primary street location or international airport terminal entry), the configuration sub-panel must capture independent input criteria:

Pickup Fee: A numeric entry field initialized with a custom $ currency indicator symbol to handle custom delivery surcharges.

Instructions for Renter: A large rich-text instruction block designed to securely distribute custom handoff access details (such as lockbox code strings or parking tier directions) to verified renters upon booking completion.

## FR-ACS-UPL-7. Vehicle Pricing

FR-ACS-UPL-7.1 The framework presents an integer currency container labeled "Daily Rate" featuring a persistent placeholder display reading exactly "$ / day", forcing hosts to enter an integer value representing their flat baseline compensation per 24-hour block.

Validation Rules (Strictly Mandatory): This field is strictly mandatory. Decimals, negative values, or empty submissions shall be explicitly blocked by the frontend validation engine and display an error message. The system shall enforce a practical bounding limit for daily pricing, requiring a Minimum of $10 and a Maximum of $10,000 per 24-hour block to prevent extreme pricing anomalies. Negative values (< 0), decimals, or empty submissions shall be explicitly blocked by the frontend validation engine. If the input violates these boundaries, the system shall display an inline error message: "Daily rate must be a whole number between $10 and $10,000."

FR-ACS-UPL-7.2 To stimulate prolonged trip lengths, the module provides three distinct percentage deduction input containers under the label "Trip Discounts":

3-day discount: Percentage field input.

7-day discount: Percentage field input.

30-day discount: Percentage field input.

Range Limit: These fields are optional. If a value is inputted, the system shall enforce a strict numeric constraint, accepting only whole integers between 0 and 99. Decimals, negative values, or values > 99 shall be blocked. Error message: "Discount must be a whole number between 0 and 99."

Logical Hierarchy Constraint: To encourage prolonged trips, the system shall enforce a strict logical progression where discounts must not decrease as the trip duration increases: 3-day discount ≤ 7-day discount ≤ 30-day discount. If a host violates this logic (e.g., setting a 3-day discount higher than a 7-day discount), the frontend validation engine shall block the input and display an inline error message: "Longer trip discounts must be equal to or greater than shorter trip discounts."

## FR-ACS-UPL-8. Vehicle Availability & Safety Rules

FR-ACS-UPL-8.1 Operational Notice Window

The system provides an interactive dropdown selection component labeled "Advance Notice" allowing hosts to establish a strict mandatory protective hourly lead time buffer window before booking validation occurs (e.g., 6 hours).

FR-ACS-UPL-8.2 Interactive Calendar Blocking

The step coordinates an interactive grid calendar module mapping days chronologically. Users can click and drag over consecutive dates to activate a selection band state. Upon selection, clicking a prominent execution control button labeled "Block Selected Dates" locks the date blocks out from search availability queries.

FR-ACS-UPL-8.3 Safety & Usage Policy Enforcement

The system shall programmatically fetch the standardized marketplace operational ground rules from the CMS that the renter implicitly accepts upon checkout:

No Smoking: Absolutely no smoking or vaping inside the vehicle.

Refuel to Level: Return the vehicle with the same fuel/charge level.

Keep Tidy: Remove trash and maintain interior cleanliness.

No Off-Roading: Vehicles must remain on paved public roads only.

The rendered guidelines shall be displayed as read-only informational blocks on the host's configuration screen and dynamically injected into the renter's checkout interface for systemic validation.

## FR-ACS-UPL-9. Vehicle Review

FR-ACS-UPL-9.1 Comprehensive Summary View: The system shall render a consolidated, read-only preview layout titled "Review Your Listing" with a subtext prompting the user to review all information before submission. The layout shall be structured into distinct summary blocks:

Vehicle Details: Displays VIN, Make / Model, Year, and Plate, Odometer, Fuel Type, Transmission.

Pricing & Terms: Displays Daily Rate, Trip Discounts.

Verification Status: Displays the upload status (with a green checkmark icon) for the Vehicle Registration Document and Insurance Policy Document.

FR-ACS-UPL-9.2 Sectional Edit Controls: Each summary section block shall feature a prominent "Edit" interactive text link aligned to the right. Clicking this link shall bypass the linear flow, routing the host directly back to that specific wizard step to modify parameters without losing the overall session data.

FR-ACS-UPL-9.3 Footer Navigation & Auto-Save Indicator: The bottom footer shall feature a "<- Back" button on the left to return to the previous step. Directly adjacent to the primary action button, the system shall display a persistent text indicator reading exactly: "Saving draft automatically..." to assure the user that their payload is cached.

FR-ACS-UPL-9.4 Final Payload Submission: The system shall display a primary action button labeled exactly "Submit Listing for Review". Upon the host clicking this button, the frontend shall compile the entire vehicle payload array, execute a final validation check, and dispatch a commit request to the backend repository.

FR-ACS-UPL-9.5 Post-Submission State Mutation:

The vehicle record shall permanently exit the incomplete "Draft" state.

The system shall automatically transition the listing status to "Pending Review" (flagging it for Admin verification).

The system shall instantly route the user out of the wizard and into the Host Listing Management dashboard, triggering a green success toast notification.

FR-ACS-UPL-9.6 Edge Cases & Error Handling (Submission Exceptions):

Edge Case 1: Incomplete Payload (Bypassed Validation): If the backend detects that mandatory data (e.g., Insurance Document) is missing or corrupted when "Submit Listing for Review" is clicked, the system shall intercept the submission, keep the user on the Review screen, highlight the incomplete section in red, and display an error toast: "Missing required information. Please edit the highlighted sections before submitting."

Edge Case 2: Idempotency (Anti-Double Submit): To prevent duplicate listing creations, the system shall instantly disable the "Submit Listing for Review" button upon the first click and display a loading spinner. Duplicate clicks must be ignored by the backend.

Edge Case 3: Network Timeout/Failure: If the API request times out or fails to reach the server during submission, the button shall revert to its active state and the system shall display a warning banner: "Failed to submit listing. Please check your network connection and try again."

Edge Case 4: Cross-Tab Data Invalidation: If the user opens the draft in another browser tab and deletes a required document, returning to the first tab and clicking "Submit" shall trigger a full payload re-validation. The backend must reject the stale payload and trigger the error flow defined in Edge Case 1.

## FR-ACS-UPL-10. Historical Step State Retention

FR-ACS-UPL-10.1 The system shall cache and persist all successfully validated data inputs across all completed phases (Steps 1 through 7) in a temporary local session state draft object. If the user uses the wizard navigation controls to return to an earlier step, the system shall pre-populate all fields with the saved data attributes instead of resetting the forms.

FR-ACS-UPL-10.2 Upstream Mutation Re-Validation If a host navigates back to Step 1 from a subsequent step (up to Step 8) and attempts to jump forward to their furthest unlocked phase, the frontend router validation engine shall intercept the routing command and evaluate the structural integrity of the input data:

No Data Mutation: If the VIN, plate numbers, and critical baseline parameters remain completely unchanged from the initial ingestion pass, the system shall seamlessly authorize the route change and reload the host directly onto their furthest unlocked interface layer with all historical step data fully loaded and intact.

Core Data Mutation / VIN Reset Cascade: If the user alters or deletes the VIN in Step 1, the system shall instantly invoke the purge protocols defined in FR-ACS-UPL-2.1. The system shall programmatically strip the completion verification tokens for all subsequent steps (Steps 2–8), force-route the viewport back to Step 2, and block direct forward skipping until the newly updated vehicle profile has been sequentially completed and re-validated.

# Summary Table

| Field / Component Name | Input Type | Validation Constraints & Rules | System Action on Success | System Action on Failure |
|---|---|---|---|---|
| Vehicle Identification Number (VIN) | Text Input | Mandatory; Enforces exactly 17 alphanumeric characters; converts to uppercase; auto-strips letters I, O, Q. | Automatically triggers asynchronous background lookup to the external NHTSA API node. | Throws "Invalid VIN Format" exception indicator text; locks down spec fields. |
| Vehicle Details: Automated Group (Make, Model, Trim, Year, Category, Transmission, Drive Config, Fuel Type) | Read-Only Fields | Read-only structural inputs (Make, Model, Year, Fuel Type, etc.). | Auto-populates data payload directly via successful NHTSA API response; unlocks odometer field. | Maintains total immutable locked field state; blocks user input. |
| Vehicle Details: Manual Group (Plate Number, Registration State, Color, Seats, Range, Odometer) | Interactive Inputs |  |  |  |
| Odometer (mi) | Numeric Input | Mandatory; Enforces numerical data parameters exclusively. | Saves integer value to the active vehicle listing draft structure. | Triggers validation error; blocks progression past Step 1. |
| Vehicle Registration Paperwork | Media Upload | Target dropzone; Requires a minimum of 1 file and captures a maximum of 2 files (.jpg, .png, .pdf up to 10MB). | Caches document attachment reference variables. | Rejects file payload configuration; prevents step submission. |
| Vehicle Insurance Card | Media Upload | Target dropzone; Requires a singular (1) digital file copy. | Maps insurance asset token to listing draft data record. | Halts document submission flow. |
| Insurance Policy Expiration Date | Date Picker | Mandatory; Calendar selection layer disabled for all past and current dates; future dates only. | Captures valid future timestamp variable for automated expiration system tracking. | Prevents date saving interaction; forces valid timeline input. |
| Vehicle Media Asset Gallery | Multi-File Dropzone | Multi-asset ingestion; Enforces a minimum of 1 photo and caps at a maximum ceiling of 10 photos (.jpg, .png up to 10MB each). | Uploads and caches image array bucket directly to the listing file profile database. | Rejects excess or invalid files; throws file size/format warning banner. |
| Vehicle Display Title | Automated String | Non-editable by user. Automated concatenation calculation executing string formula: [Make] + " " + [Model]. | Dynamically locks string headline asset for public marketplace presentation layouts. | N/A (System-managed backend string generation ensures zero input failure). |
| Dynamic Feature Selection Matrix | CMS Toggle Chips | Dynamic binary selection chips (True/False states) dynamically iterated via Central CMS API data payload. | Commits compiled boolean taxonomy selection array to listing ID profile row. | N/A (CMS service fallback rules preserve default baseline taxonomy arrays). |
| Custom Feature Token Input | Text Input + Button | Open-ended text block utilizing an independent click action trigger button labeled "+ Add Custom Feature". | Injects user's custom string as a localized tag stored exclusively on that listing ID; bypasses global CMS storage. | Triggers character ceiling constraint rules if tag length limits are violated. |
| Pickup Location Configuration | Map Search View | Address lookup string resolving to map coordinates via search interaction element. | Renders address item row; instantiates localized input panel wrapper for pickup fees and renter instructions. | Fails to plot point; prompts user to input a valid mapping address coordinate. |
| Marketplace Safety Guidelines | Content Block | Read-only operational guidelines dynamically drawn straight from Central CMS repository records. | Binds active policy content version directly to listing checkout session variables. | N/A (Admin modifications in CMS push real-time template updates globally without system downtime). |

# ✅ Host Listing Management

# Software Requirements Specification: Host Listing Management

The Listing Management feature allows hosts to seamlessly monitor live marketplace assets, execute inline quick-actions, resume cached onboarding sequences, or launch a multi-tab structural edit workspace to tweak identity criteria, pricing, calendar blockages, and geographic pickup fee indices.

| Attribute | Details |
|---|---|
| Actor | Host |
| Trigger | The system shall render Homepage interface when the user triggers Clicking the “My Listings” navigation container |

## FR-ACS-LIM-1 Listing Overview

FR-ACS-LIM-1.1 The system shall present a text input bar reading exactly "Search fleet by plate, model, or status..."

Upon focus, it shall accept alphanumeric characters to search for listings by name, plate number, model.

FR-ACS-LIM-1.2 The system shall display isolated sub-navigation menu allowing hosts to sort current rows via four specific filter tab metrics:

All Tab: Displays the absolute aggregated total of all vehicles tied to the Host ID.

Listed Tab: Limits card generation exclusively to active assets visible to marketplace search engines.

Unlisted Tab: Isolates permanent or long-term deactivated vehicle listings.

Draft Tab: Displays incomplete onboarding instances waiting for initial submission validation.

FR-ACS-LIM-1.3 Progressive Incomplete Setup Card:

FR-ACS-LIM-1.3.1 If a record evaluates to an unsubmitted configuration state, the card component shall:

Display a blue badge to the text: "DRAFT".

Enforce a placeholder media backdrop displaying the helper string text: "Setup in progress...".

Embed a prominent blue primary action button reading "Complete Setup". Tapping this button instantly loads the multi-step onboarding wizard to its furthest valid state.

FR-ACS-LIM-1.3.2 If the host has drafted a new vehicle but has not yet uploaded any media assets or setup a specific vehicle make/model configuration during the progressive setup flow:

The system shall fall back to rendering a hardcoded default system skeleton graphic asset in place of the standard media backdrop wrapper.

The system shall replace the standard dynamic title concatenation string with a hardcoded placeholder identity string reading exactly: "New Vehicle".

FR-ACS-LIM-1.4 Live Asset Interactive Profile Cards

FR-ACS-LIM-1.4.1 For valid active or inactive vehicle records, the dashboard grid shall generate standalone profile cards displaying the structural layouts:

The Profile Metadata Block: Displays a clean color-coded status indicator chip (Listed = Light Green, Unlisted = Light Grey), alongside the vehicle title [Make] + [Model].

It must render the lowercase alphanumeric space-trimmed license plate string directly above the calculated flat base daily rate (e.g., "$85/day").

FR-ACS-LIM-1.4.2 Each valid vehicle profile card must anchor exactly three uniform bottom icon action buttons labeled as: Pricing, Calendar, and Pickup.

Clicking any of these individual triggers shall bypass global page routers and link the host straight into that exact contextual sub-tab layout within the master editing suite.

FR-ACS-LIM-1.5 The system shall display a “+” button to allow hosts to create a new vehicle.

Clicking this button shall instantly bypass any active dashboard status filters (All, Listed, Unlisted, Draft) and route the host directly into Step 1 of the vehicle onboarding creation wizard, initializing a brand new vehicle record instance in a Draft state.

## FR-ACS-LIM-2 Listing Details Edit

FR-ACS-LIM-2.1 Fixed Identity Ledger: When the host edits an active vehicle profile via the dashboard tab router, the system shall group all foundational tracking elements into a prominent container titled "Vehicle Identification".

To eliminate catalog fraud, the system shall display the fields MAKE / MODEL, PRODUCTION YEAR, LICENSE PLATE, and VIN in a locked read-only text field format.

The values must remain unchangeable unless a formal administrative document audit is initiated with platform support specialists.

FR-ACS-LIM-2.2 Odometer Metric Control: The system shall expose a specific numeric field layer card titled "Current Mileage (mi)". It allows the host to input an integer representing the car's current total mileage configuration.

Anti-Rollback Validation Rule: The system shall strictly compare the newly inputted integer against the vehicle's last recorded odometer value in the database.

The new value must be greater than or equal to (>=) the current database value.

If the host inputs a value strictly less than the current record, the system shall block the update, flag the input field in an error state, and display an inline validation error message: "New mileage cannot be lower than the current system record ([Current_Mileage] mi)."

FR-ACS-LIM-2.3 Description Box: The system shall anchor a large, text area container titled "Vehicle Description" containing a live inline validation text counter set to a hard-stop ceiling rule of precisely 1,000 characters.

FR-ACS-LIM-2.4 Gallery Layout Matrix: The module titled "Vehicle Photos" shall display a thumbnail tracking string showing active vs capacity metrics (e.g., "7/10 Photos Uploaded"). The first image grid location must display an overlay indicator banner reading exactly "MAIN" to establish the search results hero thumbnail.

Listing Activation Constraint: To successfully activate and publish a listing to the marketplace ("Listed" state), the system shall strictly require a minimum of 1 uploaded photo designated as the MAIN image.

Media Format & Size Rules: Accepted file formats are strictly limited to .jpg and .png. Each individual image file must not exceed a maximum file size of 5MB.

FR-ACS-LIM-2.5 Binary Features & Custom Chip Array:

System Features: Renders the core platform feature matrix accompanied by functional toggle switches. Toggling updates the searchable attributes instantaneously.

Custom Features: Houses an alphanumeric input bar with placeholder text reading exactly "e.g., Bike Rack, Toll Pass" anchored to a blue "+" action box. Committing a entry dynamically appends a dismissible text chip to the sub-tray layout below it (e.g., Child seat included X).

FR-ACS-LIM-2.6 Confirmation Trigger

FR-ACS-LIM-2.6.1 "Discard Changes" Button: Clicking this button immediately purges all uncommitted modifications (including odometer updates, description text, photo gallery changes, and custom features) from the temporary workspace cache, reverting all fields back to their last synchronized database state.

FR-ACS-LIM-2.6.2 "Save Settings" Button: Clicking this button validates all input formatting and constraints (e.g., odometer anti-rollback rule, 1000-character description limit) and dispatches a single optimization request to commit the vehicle details permanently to the backend repository. Upon successful processing, the system shall display a green success notification at the top of the viewport reading exactly: "Listing details updated successfully."

## FR-ACS-LIM-3 Listing Pricing Edit

FR-ACS-LIM-3.1 Pricing Data Initialization

Upon the host triggering the selection of the "Pricing" sub-tab container, the system shall instantly load and pre-populate all field values (Daily Rate, 3+ Day, 7+ Day, and 30+ Day Trip inputs) into their respective interactive UI blocks.

FR-ACS-LIM-3.2 Base Daily Rate Input

The system shall provide a text box displaying a prefixed standard $ currency indicator symbol alongside a responsive numerical field used to adjust the baseline 24-hour leasing price point.

Validation Rules (Mandatory): This field is strictly mandatory. The system shall enforce a practical bounding limit requiring a Minimum of $10 and a Maximum of $10,000 per 24-hour block. Zero (0), negative values (< 0), decimals, or empty submissions shall be explicitly blocked by the frontend validation engine.

If the input violates these boundaries, the system shall display an inline error message: "Daily rate must be a whole number between $10 and $10,000."

FR-ACS-LIM-3.3 Duration-Based Tier Percentage Reductions:

To encourage extended vehicle booking cycles, the system shall provide a multi-input text block titled "Trip Discounts" that structures incremental percentage deduction metrics across three distinct milestones:

3+ Day Trip Input: Captures an integer adjusting the percentage discount applied automatically to any booking duration matching or exceeding 3 consecutive calendar days.

7+ Day Trip Input: Captures an integer adjusting the percentage discount applied automatically to any booking duration matching or exceeding 7 consecutive calendar days.

30+ Day Trip Input: Captures an integer adjusting the percentage discount applied automatically to any booking duration matching or exceeding 30 consecutive calendar days.

Validation Constraint Rules: The input fields shall only accept numeric values between 0 and 99.

FR-ACS-LIM-3.4 Confirmation Trigger

FR-ACS-LIM-3.4.1 "Discard Changes" Button: Clicking this button purges all uncommitted rate and discount modifications from the temporary workspace cache, reverting fields to their last synchronized database state.

FR-ACS-LIM-3.4.2 "Save Settings" Button: Clicking this button validates formatting and dispatches a single optimization request to commit the pricing parameters permanently to the backend repository.

The system shall display a green success notification at the top of the viewport reading: "Pricing settings updated successfully." The text fields will refresh to display the newly committed rate and discount percentages.

Non-Retroactive Pricing Rule: Any modifications to the Daily Rate or Trip Discounts shall strictly apply only to new booking requests initiated after the save action is successfully processed. All existing bookings (including Pending Approval, Pending Payment, Confirmed, and In-Progress trips) shall remain permanently locked to the original pricing agreed upon at the time of their creation.

Success State: The system shall display a green success notification at the top of the viewport reading: "Pricing settings updated successfully." The text fields will refresh to display the newly committed rate and discount percentages.

## FR-ACS-LIM-4 Listing Availability Edit

FR-ACS-LIM-4.1 Calendar Sheet:

FR-ACS-LIM-4.1.1 Upon the host clicking or navigating to the "Calendar" sub-tab panel wrapper, the interface shall trigger an asynchronous data loading state.

The system shall dispatch an optimized, parameterized request fetching the host vehicle's booking schedules and manual overrides for the currently visible month window plus a rolling 1-month forward lookup vector.

FR-ACS-LIM-4.1.2 While this payload resolves, the 7-column calendar sheet layout framework shall project an animated, desaturated visual skeleton placeholder matrix to indicate active loading and maintain layout stability.

FR-ACS-LIM-4.1.3 Once the data resolves successfully, the skeleton states are instantly replaced by fully functional grid cells populated with their respective database state colors. If a severe system network timeout occurs, the calendar matrix shall drop back to a safe fallback rendering state: locking all editable cells as Blocked and projecting a clear toast notification warning reading: "Failed to synchronize availability schedule. Retrying..."

FR-ACS-LIM-4.1.4 The sheet template header displays the active month and year alongside arrow directional control toggles.

FR-ACS-LIM-4.2 Calendar Cell Color-State Ledger:

FR-ACS-LIM-4.2.1 Cell Color-State Definitions

The individual grid cell nodes must parse data models and render colors mapped precisely to their underlying availability tokens:

| Cell State Token | Description | Visual Indicator | Host Mutability | Permitted Interaction / System Rule |
|---|---|---|---|---|
| Available (Default) |  | Uncolored / White | Fully Editable | Can be selected as an anchor cell for a click-and-drag sequence. Transitions to Selected during interaction and commits to Blocked upon clicking the upper action button. |
| Blocked | Shows custom unavailable manually locked down by the host to prevent customer booking requests | Solid Red | Fully Editable | Can be selected as an anchor cell for a click-and-drag sequence. Transitions to Selected during interaction and reverts to Available upon clicking the "Unblock Selected Dates" upper action button. |
| Selected | Indicates cells clicked or highlighted by the host during their active selection session | Light Blue | Volatile Session State | Represents the active client-side scratchpad selection pool. It is highly mutable during the active gesture but cannot be saved directly until a state transformation button is clicked. |
| Booked | Reflects dates reserved by a renter for a confirmed active trip | Light Green | Strictly Locked (Read-Only) | Programmatically protected to secure confirmed customer contracts. Bypassed entirely by click-and-drag selections. Cannot be edited, modified, or overwritten by the host under any workflow. |

FR-ACS-LIM-4.3 Modification Action Trigger

FR-ACS-LIM-4.3.1 Dynamic Volume Calculation: Click-and-drag actions across editable cells dynamically compute selection volume and update the upper action button.

FR-ACS-LIM-4.3.2 Pure-State Selection Constraints: The initial clicked cell sets an unchangeable session anchor state. Moving the pointer filters selections based on this anchor:

FR-ACS-LIM-4.3.2.1 Available Anchor (Blocking): Selects only adjacent available cells. Pre-existing Blocked, Booked, or Unavailable cells crossed are bypassed.

FR-ACS-LIM-4.3.2.2 Blocked Anchor (Unblocking): Selects only adjacent Blocked cells. All other cell states crossed are bypassed.

FR-ACS-LIM-4.3.2.3 Read-Only Guardrail: Initial clicks on Booked cells immediately abort the selection routine.

FR-ACS-LIM-4.3.3 Dynamic Label Transformation: Button text dynamically updates based on selection count [X] and the anchor state:

Blocking Configuration: Reads exactly "Block [X] Selected Dates". Clicking saves a blocked state to the scratchpad cache.

Unblocking Configuration: Reads exactly "Unblock [X] Selected Dates". Clicking clears the blocked token in the scratchpad cache.

FR-ACS-LIM-4.4 Confirmation Trigger

FR-ACS-LIM-4.4.1 "Discard Changes" Button: Clicking this shall immediately purge all uncommitted date modifications, clear the current selection scratchpad cache, and revert the grid cells back to their last synchronized database state.

FR-ACS-LIM-4.4.2 "Save Settings" Button: Clicking this shall collect all pending date status changes (e.g., custom date blocks added during the session), compile them into a unified payload, and dispatch a single optimization request to the vehicle repository backend to commit the changes permanently to the live asset listing.

Upon successful processing of the confirmation action payload, the system locks active field interactions temporarily, commits the database payload, and projects a green success viewport toast reading: "Calendar settings updated successfully."

## FR-ACS-LIM-5 Listing Pickup Locations Edit

FR-ACS-LIM-5.1 Pickup Location Data Initialization

FR-ACS-LIM-5.1.1 Upon the host triggering the selection of the "Pickup" sub-tab panel wrapper , the system shall dispatch an authenticated asynchronous request to fetch the fleet location pickup profiles.

FR-ACS-LIM-5.1.2 During payload resolution, the pickup container shall render a skeleton loading structural layout to ensure interface continuity.

FR-ACS-LIM-5.1.3 Once resolved, the system maps the active location arrays. If the asset does not possess any configured custom drop-off locations, the view state shall default to displaying only the vehicle's registration home base address tagged with the "Primary" structural badge.

FR-ACS-LIM-5.2 Pickup Hub Overview

FR-ACS-LIM-5.2.1The sub-tab titled Pickup shall render a structured list detailing all delivery points currently configured for the specific asset profile.

FR-ACS-LIM-5.2.2 The card shell anchors a right-aligned utility link button labeled precisely "+ Add Custom" to append new location search nodes to the listing's delivery map.

FR-ACS-LIM-5.2.3 Each delivery point item container displayed within the layout framework must render data:

Location Title: Displays the primary geographic destination

Hand-off Instructions: Renders descriptive sub-text mapping out specific terminals or pickup zones directly beneath the primary title layout block.

Primary Inventory Anchor Token: If a specific location record represents the vehicle's permanent home address, the interface shall append a solid blue status badge reading exactly "Primary" adjacent to the Location Title element.

Pickup fee: Renders the active delivery fee calculated for that specific destination

FR-ACS-LIM-5.3 Location Editing

FR-ACS-LIM-5.3.1 Inline Dropdown Expansion Block: Clicking the inline edit icon tool adjacent to any existing pickup location row item shall dynamically toggle the expansion of an integrated fields input drawer positioned directly below the specific location card component.

The expanded panel layout must render five key functional inputs:

Geographic Address Input (Address search string)

Interactive Map Node (Visual map pinpoint viewport)

Pickup Fee Input (Numeric field prefixed with a $ currency symbol)

Hand-off Instructions Textbox (Rich-text container for custom host guidelines)

FR-ACS-LIM-5.3.2 Immutable Location Lock Rules: To prevent host delivery bait-and-switch schemes and protect renter trip confirmations, the system shall evaluate whether a specific location has been actively utilized (i.e., it is linked to a past, current, or upcoming confirmed Booked reservation):

If Location Has Been Used: The system shall permanently freeze the core geographic attributes. The Geographic Address Input, and Interactive Map Node components must transition to an immutable, disabled read-only view state. The host shall not be permitted to modify the physical location address.

Permissible Adjustments: While the address fields are locked, the host remains authorized to modify the operational criteria: the Delivery Fee Input and the Hand-off Instructions Textbox remain fully interactive and editable.

Hide Location: If a host wishes to deprecate a locked/frozen geographic destination, the layout must provide a dismiss/remove checkbox button wrapper. Activating this flag immediately flags the record as inactive, hiding it entirely from future marketplace search results while keeping past booking data structures intact..

Primary Location Protection Rule): The system shall strictly prohibit the host from hiding a location that is currently designated with the "Primary" badge. If the host attempts to activate the "Hide" flag on the Primary Location, the frontend validation engine shall block the action, disable the checkbox, and display an inline error message/tooltip reading exactly: "Cannot hide the primary location. Please designate a different location as primary first."

FR-ACS-LIM-5.3.3 Button Action

FR-ACS-LIM-5.3.3.1 "Cancel Edit" Button: Clicking this shall immediately collapse the inline drawer component, wipe any uncommitted alphanumeric modifications made within the input fields from local memory cache, and gracefully restore the row item back to its default read-only summary state view layout.

FR-ACS-LIM-5.3.3.2 "Update Location" Button: Clicking this shall validate all field formats (e.g., confirming the currency mask values inside the Pickup Fee ($) input field).

Once local interface assertions pass, it caches the updated local attributes (Pickup Fee, Hand-off Instructions, Hide Toggle Status) into the row context dataset before collapsing the panel.

The system closes the input tray stream gracefully, and projects a green success viewport toast reading exactly: "Pickup locations updated successfully."

FR-ACS-LIM-5.3.4 Add Pickup Locations

Clicking "+ Add Location" appends a totally clean, fresh version of the Dropdown Expansion Drawer (FR-ACS-LIM-5.3.1) into the active screen viewport.

## FR-ACS-LIM-6 Listing Status Control

FR-ACS-LIM-6.1 The system shall display a persistent status toggle switch directly within the sub-header viewport tier, consistently aligned across the Details, Pricing, Calendar, and Pickup configuration workspace sheets.

FR-ACS-LIM-6.2 Clicking the toggle instantly launches a modal confirmation dialogue box overlaying the active viewport before any state change executes.

FR-ACS-LIM-6.3 Action Routing:

Confirming "Change Status": Clicking the primary button inside the modal commits the change directly to the production database.

Canceling: Clicking cancel aborts the transaction, closes the modal, and leaves the toggle unchanged.

FR-ACS-LIM-6.4 Post-Commit Updates:

Active State ("Listed"): Sub-header updates to a light green badge reading exactly "Listed". The vehicle asset goes live on the marketplace search engine.

The system triggers a green success toast notification at the top viewport tier reading exactly: "Listing is now active on the marketplace.

Inactive State ("Unlisted"): Sub-header updates to a light grey badge reading exactly "Unlisted". The asset is hidden from active searches, while active or upcoming user trips remain protected from cancellation.

The system triggers a neutral informational toast notification at the top viewport tier reading exactly: "Listing deactivated. Existing upcoming bookings remain protected."

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Listing Overview Grid | Displays vehicle profiles filtered by tabs (All, Listed, Unlisted, Draft) with quick-edit shortcuts (Pricing, Calendar, Pickup). | A toggle switch allows the Host to instantly change the listing status (Listed vs. Unlisted) via a modal confirmation. |
| Vehicle Details & Odometer | Core identity fields (VIN, Make, Model, Plate) are strictly locked as read-only. Host can update the Odometer mileage. | Anti-Rollback Rule: If the newly inputted odometer integer is strictly less than the current database record, the system blocks the update and throws an error. |
| Vehicle Photos | Accepts up to 10 photos (.jpg/.png, max 5MB). Requires at least 1 photo designated as the "MAIN" image to activate a listing. | Invalid file types or uploads exceeding 5MB are rejected. |
| Pricing & Discounts | Enforces a Daily Rate between $10 and $10,000 (whole numbers). Trip Discounts must follow a logical progression (3-day ≤ 7-day ≤ 30-day). | Logic Violation: Entering decimals, negative values, or breaking the discount hierarchy (e.g., 3-day discount > 7-day discount) triggers a hard block and validation error. |
| Availability Calendar | Allows Hosts to block or unblock available dates using click-and-drag. "Booked" cells are strictly protected and read-only. | Sync Failure Fallback: If the calendar data fails to synchronize due to a network timeout, all editable cells safely fall back to a "Blocked" state with a retry warning. |
| Pickup Locations | Hosts can add delivery points or edit custom fees/instructions. | Immutable Lock: If a location is tied to any past or active booking, its physical address fields are permanently frozen/read-only. <br>Primary Lock: The system strictly prohibits hiding the "Primary" location. |
| Listing Status Control | A toggle switch allows the Host to instantly change the listing status (Listed vs. Unlisted) via a modal confirmation. | Switching to "Unlisted" hides the car from marketplace searches, but the system guarantees that existing upcoming bookings remain fully protected. |

# ✅ Host Booking Management

# Software Requirements Specification: Host Booking Management

The Host Booking Management feature allows hosts to seamlessly monitor live reservation lifecycles, execute quick-actions for pending requests, track vehicle hand-offs via user-submitted media, and manage post-trip verification reviews through a centralized workspace.

| Attribute | Details |
|---|---|
| Actor | Host |
| Trigger | The system shall render Host Booking Management interface when the user triggers Clicking the “Booking Management” navigation container |

## FR-ACS-HBM-1 Booking Dashboard Overview

FR-ACS-HBM-1.1 Navigation & Tab Filter Routing

FR-ACS-HBM-1.1.1 Upon clicking the "Booking Management" navigation container, the interface shall fetch active reservation layers, segmenting records into four top filter tabs:

All Tab: Displays the absolute aggregated total of all historical, current, and incoming trip entities.

Pending Tab: Isolates trips currently in the Pending Approval or Pending Renter Payment phases.

Confirmed Booking Tab: Isolates fully paid and scheduled trips currently in the Check-in, In-progress, or Check-out operational phases.

Finished Tab: Isolates all terminal state records. This includes successfully completed trips (Finished) as well as all aborted or unsuccessful requests (Approval Rejected, Canceled by Renter, Cancelled by Host, Approval Expired, Payment Failed, and Payment Expired).

Trip Status to UI Tab Mapping

| Trip Status (State Machine) | UI Trip State (Badge) | Description |
|---|---|---|
| Pending Approval Pending Payment | PENDING | Booking request is awaiting host approval or renter payment completion. |
| Check-in | CHECK-IN | Booking has been paid and is awaiting pre-trip check-in documentation. |
| In Progress | IN PROGRESS | Check-in is complete and the trip is actively ongoing. |
| Check-Out | CHECK-OUT | Trip is ending; awaiting check-out documentation. |
| Finished | FINISHED | The trip has successfully concluded and the check-out is complete. |
| Cancelled by Renter/Host Approval Rejected Approval Expired Payment Failed/Expired | CANCELLED/FAILED | Terminal states where the booking was aborted or denied. |

FR-ACS-HBM-1.1.2 If any filter tab contains an absolute count of 0 records, the list layout grid shall display a centralized, desaturated system placeholder asset with the sub-text: "No bookings found."

FR-ACS-HBM-1.1.3 Loading State: During the asynchronous data retrieval of the reservation layers, the system shall render animated skeleton UI cards within the list layout grid to indicate active loading and maintain interface stability.

FR-ACS-HBM-1.1.4 Fetch Failure State: If the API request to fetch bookings times out, returns a server error (e.g., 500), or fails due to network disconnection, the system shall strictly NOT display the "No bookings found" empty state. Instead, the system shall display a dedicated error placeholder containing a warning icon, the exact text message: "Failed to load bookings. Please check your connection and retry.", and an interactive "Retry" action button. Clicking "Retry" shall re-initiate the data fetch request.

FR-ACS-HBM-1.2 Summary & Overview Widgets: The sidebar layer must anchor two high-priority structural tracking summaries:

FR-ACS-HBM-1.2.1 Quick Summary Box: The system renders real-time calculated totals for "Today's Check-ins" and "Pending Reviews" based on the host's active vehicle fleet. If zero events are active, the metric display falls back to a hardcoded string of 0.

To ensure data accuracy, the "Today's Check-ins" metric shall strictly evaluate records based on the following calculation rules:

Timezone Definition: "Today" is strictly defined as the 24-hour period from 00:00:00 to 23:59:59 according to the Host's local device timezone.

Status Qualification: The system shall strictly count bookings that have successfully completed payment and are actively in the Check-in phase (as defined in FR-ACS-HBM-4). Bookings in the Pending Renter Payment or Pending Approval states are excluded, as the transaction is not yet guaranteed.

Completed Check-in Retention: Bookings that successfully transition from Check-in to In-progress on the current day shall continue to be counted in the "Today's Check-ins" total until the 23:59:59 daily reset, ensuring the host sees a complete picture of the day's total operations.

FR-ACS-HBM-1.2.2 Upcoming Schedule Overview:

Renders chronological date badges displaying next-in-line checked-out or checked-in vehicle models scheduled within a rolling 7-day forward horizon.

If empty, it renders an inline string reading exactly: "No departures or returns scheduled this week."

FR-ACS-HBM-1.3 Booking Action Cards:

FR-ACS-HBM-1.3.1 Universal Booking Card Layout: To ensure UI consistency across all dashboard tabs, every booking card rendered on the Host Dashboard shall universally display the following foundational information blocks:

Vehicle Identification: Vehicle Make, Model, and Year (e.g., Porsche Macan · 2021).

Renter Identification: Renter's profile avatar and first name (e.g., Michael T).

Pickup Location: The designated handover location string accompanied by a map pin icon (e.g., Downtown Parking Hub).

Dynamic Trip Timeline: A contextual timeline string mapped to the trip's current phase (e.g., Oct 12 - Oct 15, Starting at 2:00 PM, or Return on Oct 15, 10:00 AM).

Financial Value (Net Earnings): A prominently highlighted blue currency value mapped strictly to the Host Expected Earnings (Net Amount) after deducting platform fees. The system shall render the exact numeric value (e.g., $450.00) without any prepended text labels to maintain UI cleanliness.

Status Badge: A contextual status badge rendered at the top-left of the card.

For booking requests in the Pending Approval state, the booking card shall display:

A "PENDING APPROVAL" status badge.

The booking amount.

Two action buttons: "Accept" and "Decline".

Clicking either "Accept" or "Decline" shall display a confirmation modal before any booking status is updated.

The confirmation modal shall display the booking summary, including:

Vehicle information

Requested trip date and time

Pickup location

Total booking amount

"Accept" button

"Decline" button

The booking status shall only be updated after the Host confirms the selected action. Upon confirmation, the system shall transition the booking state explicitly to either Approval Rejected or Pending Renter Payment.

FR-ACS-HBM-1.3.2 A pending booking request shall automatically expire if the Host does not accept or decline the request within the configured response window.

Response Window Rules:

Standard booking requests shall provide the Host with 24 hours to respond.

Last-minute booking requests shall provide the Host with a shorter response window determined by the CMS configuration (default: 1 hour).

The response window shall be configurable through the CMS.

Inactive Request Protection (Double Validation Gate) : To prevent race conditions, the system shall strictly validate the active status of the booking request at two precise moments:

When the Host taps the initial "Accept" or "Reject" action button on the card.

At the exact millisecond the Host taps "Confirm Acceptance" or "Confirm Rejection" within the modal.

If the backend evaluates that the request has expired or been canceled by the renter at either of these validation points, the system shall strictly reject the state mutation. The frontend shall instantly close any active modals, display a warning toast reading exactly: "This booking request is no longer active.", and automatically refresh the dashboard pool to remove the stale card (synchronizing with FR-ACS-HBM-3.1.2).

Expired Request Handling: If the booking request expires before the Host takes action:

The booking request status shall be updated to "Expired".

The renter shall be notified that the booking request has expired.

Any temporary reservation hold shall be released automatically.

Canceled Request Handling: If the renter cancels the booking request before the Host takes action:

The booking request status shall be updated to "Canceled by Renter".

Any temporary reservation hold shall be released automatically.

No expiration notification shall be sent to the renter.

## FR-ACS-HBM-2 Booking Details

FR-ACS-HBM-2.1 Vehicle Details

FR-ACS-HBM-2.1.1 Asset Identity

The layout header shall display the vehicle make, model, and manufacturing year ([Make] + [Model] - [Year]) accompanied by vehicle configuration tags (e.g., Fuel Type, Seats, Transmission).

Asset Identity The layout header shall display the vehicle make, model, and manufacturing year ([Make] + [Model] - [Year]) accompanied by vehicle configuration tags (e.g., Fuel Type, Seats, Transmission).

Configuration Tags Null-Handling Rule: If any vehicle configuration tag value evaluates to null, undefined, N/A, or an empty string within the database payload (e.g., an Electric Vehicle lacking a transmission property), the system shall completely suppress and hide that specific tag badge. The UI shall strictly NOT render an empty badge or display systemic fallback strings like "null" or "undefined". Adjacent tags shall shift dynamically leftward to close any layout gaps and maintain UI symmetry.

A scrollable media carousel displaying uploaded vehicle photography must feature a responsive overlay selector link labeled "View All [X]".

Media Carousel & "View All" Constraints: A scrollable media carousel displaying uploaded vehicle photography must feature a responsive overlay selector link labeled "View All [X]".

Value Definition: The [X] variable strictly represents the total numeric count of valid, successfully uploaded photo assets for the vehicle (Maximum 10 photos, per FR-ACS-UPL-4.2). Videos are not supported.

Standard Display Rule (2 to 10 Images): If the vehicle record contains between 2 and 10 valid images, the system shall display the fully functional interactive media carousel and the “View All [X]” link, where [X] is the exact total number of valid images.

Single Image Rule (1 Image): If the vehicle record contains exactly 1 valid image, the system shall render the image as a static display container (completely disabling carousel swiping/scrolling functions) and completely suppress the "View All [X]" overlay link to prevent redundant interactions.

Zero Image Fallback (0 Images / Empty State): If the database query returns exactly 0 valid images for the vehicle (e.g., incomplete legacy data), which is distinct from a network/API load failure, the system shall strictly NOT render an empty carousel. Instead, the system shall render a single, non-interactive static image container displaying a standardized system illustration placeholder asset (clean vector car silhouette) labeled exactly: "No image available". The "View All" link shall be completely hidden.

FR-ACS-HBM-2.1.2 Feature Matrix Grid:

The system shall fetch the active configuration schema from the CMS backend defining the valid utility class groups dynamically. The interface shall iterate through the asset's feature payload stream, matching active feature tokens against these CMS-configured utility classes, and render them dynamically as uniform inline bullet points with localized text string parameters.

If custom host features exist in the data payload, the system shall dynamically append a separate, uniform group container directly below the CMS-configured blocks, capped with a standardized localized header reading exactly: "Host Custom Features".

FR-ACS-HBM-2.1.3 : Vehicle Media Load Failure (Partial vs. Full Resolution): The system shall distinctly handle complete network payload failures versus individual asset resolution errors to maximize UI availability.

Full-Payload Failure (Global Error): If a network or repository error prevents the entire vehicle media payload array from loading, the image carousel component shall cease asset loop cycles, render a desaturated fallback card containing a systemic error icon, and display an inline warning label reading exactly: "Failed to load vehicle media. Please refresh."

Partial-Item Failure (Local Fallback): If the initial payload array resolves but a specific individual image asset fails to load (e.g., broken CDN link, 404 exception), the carousel component shall remain fully interactive and functional for all successfully loaded assets. The system shall replace strictly the failed image slide with a localized placeholder graphic (e.g., a grey card with a broken-image icon) to prevent empty/blank slides from rendering within the active loop.

FR-ACS-HBM-2.1.4 If  Host Custom Features or a specific CMS-configured feature utility class evaluates to containing zero active features, the system shall dynamically suppress both the blank feature badges and the dynamically generated group header category container. It shall not render an empty layout shell on the viewport.

FR-ACS-HBM-2.2 Renter Information

FR-ACS-HBM-2.2.1 The system shall display renter profile include: name, photo profile, phone, email.

Access Control & Masking Rule (Pre-Acceptance): To enforce marketplace integrity and prevent off-platform transactions, if the booking is currently in the Pending Approval phase, the system shall strictly mask the renter's contact credentials (e.g., +1 (***) ***-3456 and a***@example.com).

Full Disclosure (Post-Acceptance): Immediately after the Host clicks "Accept booking" (transitioning the state to Pending Renter Payment or beyond), the system shall unmask and display the complete phone number and email strings.

Interactive UX (Action Links & Copy): When fully unmasked, the contact strings shall NOT be plain read-only text. The system shall render the phone number as an active tel: hyperlink and the email as an active mail to: hyperlink to allow instant native device communication. Additionally, a subtle "Copy" icon shall be appended next to each field to allow the Host to copy the credentials to their clipboard.

FR-ACS-HBM-2.2.2  The system shall display an amber badge Driver License Verification status.

"UNVERIFIED" State: Displays an amber badge reading "UNVERIFIED" and Unverified State Helper Text directly below the badge reading exactly: "This driver's identity hasn't been verified by the system yet. You may manually inspect their physical documents at vehicle hand-off for your own assurance; however, please note that this off-platform check will not update their verification status in the system."

"VERIFIED" State: Once the Admin manually approves the submitted documents, the badge transitions to a green "VERIFIED" chip.

Cross-Session Verification Sync Constraint: To prevent race conditions where the Admin updates the Renter's verification status while the Host is actively viewing the Booking Details tab, the system shall implement a silent re-fetch mechanism (mirroring FR-ACS-CKO-1.4).

Trigger: Whenever the browser window regains active focus, or upon a manual page refresh (F5), the system shall silently re-evaluate the Renter's active verification profile from the server. (Note: Periodic polling is strictly not required).

Behavior: If the system detects a state mutation (e.g., transitioning from UNVERIFIED to VERIFIED), it shall seamlessly update the status badge and helper text in the UI.

Non-Disruption Rule: This background synchronization shall strictly NOT disrupt any active modal overlays, force a full-page reload, or block the Host if they are in the middle of executing an "Accept" or "Reject" booking action.

FR-ACS-HBM-2.2.3 Profile Anomalies & Fallback State: If a profile fails to load, is deleted, or is deactivated:

Image falls back to a default user skeleton silhouette icon.

Customer display name displays exactly: "Unavailable Renter Profile".

Action Suspended Constraint: If the renter profile enters this unavailable fallback state while the booking is in the Pending Approval phase, the system shall strictly prevent the Host from proceeding with the transaction. The system shall instantly transition all active booking action buttons (e.g., "Accept booking" and "Reject booking") into a disabled, unclickable visual state. The system shall display an inline localized warning indicator directly below the action buttons reading exactly: "Booking actions suspended: Renter profile is no longer active or available."

FR-ACS-HBM-2.3 Trip Summary

FR-ACS-HBM-2.3.1 Renders a clean structural grouping displaying the precise fulfillment rules of the active transaction instance:

Pickup & Return Row (Same-Location Constraint): Specifies the designated transfer facility coordinates. In Phase 1 (MVP), the platform strictly does not support one-way rentals. The Return location must always be identically matched to the selected Pickup location. Therefore, the system shall render this as a single unified data row displaying the confirmed address (and any associated pickup fee, if applicable).

Dates Row (Timezone & DST Constraints): : Reflects explicit timeline boundaries detailing calendar days alongside precise hour check-in and check-out targets

Timezone Anchor & Display Rule: All dates and times across the trip summary UI shall be strictly formatted and displayed in the local timezone of the vehicle's confirmed Pickup Location, regardless of the user's current device or browser timezone. To prevent ambiguity, the system shall explicitly append the localized timezone abbreviation or UTC offset to the UI string (e.g., Oct 12, 10:00 AM PDT - Oct 15, 10:00 AM PDT).

Daylight Saving Time (DST) Transition Rule: To prevent billing anomalies and scheduling overlaps during DST shifts (e.g., "Spring Forward" or "Fall Back"), the underlying rental duration calculation, pricing ledger, and grace period engines shall compute elapsed time strictly utilizing absolute UTC timestamps (Epoch time). Local time display shifts caused by DST transitions shall strictly NOT alter the absolute 24-hour elapsed billing cycle logic.

FR-ACS-HBM-2.3.2 Financial Ledger Execution (Host Earnings Model Synchronization): To prevent data inconsistencies across the platform, the financial ledger block on the Host's Booking Details screen shall strictly map to the "Host Earnings Breakdown" model as defined in the Financial Management module (FR-ACS-FIN-3.3). The ledger shall NOT display the renter's checkout breakdown. It shall programmatically compile and display the following exact line items:

Gross Fare (+): Displays the combined total transaction value. Formula: Base Trip Fee + Trip Fee + Pickup Fee + Tax.

ArcShare Platform Fee (Calculated dynamically via CMS rate snapshot)

Post-Trip Reimbursement (+): (If applicable) Displays any approved post-trip financial adjustments added to the host's payout after the trip is completed (e.g., Damage, Tolls).

Total Net Earnings (=): A visually highlighted terminal row compiling directly above the baseline, representing the final expected host payout. Formula: [Gross Fare] - [ArcShare Platform Fee] + [Post-Trip Reimbursement].

Zero-Value Transparency Constraint: To maintain strict financial transparency, cross-screen consistency, and ensure accurate accounting auditability for the Host, the system shall strictly render all defined ledger line items (e.g., Pickup Fee, Post-Trip Reimbursement) even if their calculated execution evaluates to $0.00.

Unlike standard UI components (e.g., Vehicle Features) which suppress empty states, financial rows shall strictly NOT be hidden or collapsed when their value is zero. The system shall explicitly render the exact string "$0.00" formatted to the local currency layout. (Rationale: A $0.00 value represents a successfully calculated parameter rather than a missing data state).

FR-ACS-HBM-2.3.3 Trip Ledger Data Missing/Load Failure (Action Segregation Constraint): If the financial record fails to resolve or encounters a loading error during runtime compilation, the ledger fields shall be strictly blocked from rendering an inaccurate balance. The card container shall project an isolated status block reading exactly: "Error compiling financial overview." accompanied by an interactive "Retry" button to allow the Host to manually re-fetch the ledger payload.

To prevent blocking critical operational workflows, the system shall selectively disable primary actions based strictly on their financial dependency across lifecycle phases:

Pending Phase ("Accept booking"): STRICTLY DISABLED. The system must prevent the Host from entering a contract without transparent earnings data. The button shall transition to a disabled, unclickable state and display an inline tooltip reading: "Cannot accept booking: Financial data unavailable. Please retry."

Pending Phase ("Reject booking"): REMAINS ACTIVE. The Host shall remain able to reject the booking request regardless of the financial ledger state.

Check-out / Finished Phases ("Report Issue"): REMAINS ACTIVE. To ensure the Host does not miss the strict 24-hour reporting window, the system shall explicitly allow the submission of manual damage reports even if the base trip ledger fails to load.

FR-ACS-HBM-2.4 Asynchronous Loading & Partial Success Framework: To optimize perceived performance and prevent layout blocking, the Booking Details screen shall fetch its three primary data payloads (Vehicle Details, Renter Information, and Trip Summary) asynchronously.

FR-ACS-HBM-2.4.1 Sectional Loading State (Skeleton UI): During the data retrieval process, the system shall strictly render independent animated skeleton UI placeholder blocks constrained to each specific section's layout boundaries. The screen shall NOT use a global full-page loading spinner.

FR-ACS-HBM-2.4.2 Partial Success Rule: The system shall enforce independent component rendering. If one section's API request resolves faster than the others, that specific section shall instantly mount and display its data, while the slower sections remain in their respective skeleton loading states. A data failure in one section shall strictly NOT prevent the successful sections from rendering.

FR-ACS-HBM-2.4.3 Timeout Threshold: The system shall enforce a strict 5-second (5000ms) API timeout threshold for each independent component fetch. If a section fails to resolve within this threshold, or returns a 500/network error, the system shall clear the skeleton UI and trigger its respective fallback error state (as defined in FR-ACS-HBM-2.1.3, 2.2.3, and 2.3.3).

FR-ACS-HBM-2.4.4 Localized Retry Behavior: Whenever a specific component drops into a failure fallback state, the system shall inject a localized, interactive "Retry" action button within that specific error container. Clicking "Retry" shall re-trigger the API fetch strictly for that failed component without causing a full page refresh.

## FR-ACS-HBM-3 Trip Lifecycle Phase 1: Pending

When a host accesses an individual reservation record, the master layout must enforce a 5-stage progressive tracking line showing the exact operational state:

1. Pending → 2. Check-in → 3. In-progress → 4. Check-out → 5. Finished.

FR-ACS-HBM-3.1 Pending Approved

Action in the Trip Summary:

FR-ACS-HBM-3.1.1 The system shall render two standalone bottom buttons labeled

FR-ACS-HBM-3.1.1.1  "Reject booking":

Clicking this button shall halt immediate state changes and trigger a modal confirmation pop-up overlaying the active viewport .

Modal Content: The modal shall display the header text "Reject this booking?" alongside an explicit warning message stating: "This action cannot be undone and will release your calendar inventory slots."

Modal Options:

"Cancel" Action: Closes the modal overlay immediately without modifying the database, leaving the booking record in its originating pending configuration state.

"Confirm Rejection" Action: Commits the database status to Rejected, displays an immediate frontend confirmation toast reading exactly: "Booking request rejected", releases the vehicle asset's calendar inventory time slots, and programmatically routes the viewport back to the main dashboard overview grid layout.

FR-ACS-HBM-3.1.1.2 "Accept booking":

Clicking this button shall halt immediate state changes and trigger a modal confirmation pop-up overlaying the active viewport.

Modal Content: Displays the header text "Accept this booking?"

Modal Options:

"Cancel" Action: Closes the modal overlay immediately, leaving the booking record in its pending state.

"Confirm Acceptance" Action: Commits the reservation instance to the Pending Renter Payment state configuration. The layout instantly wipes the pending action layer from the viewport, locks the host into the transaction, and displays the "PENDING RENTER PAYMENT" UI badge. The system shall strictly wait for the renter's payment capture and shall only shift the timeline tracker forward to the Check-in phase upon successful payment confirmation (as defined in FR-ACS-HBM-4.1).

Anti-Double Booking & Calendar Lock Constraint: Immediately upon confirming acceptance, the system shall hard-lock the vehicle's calendar availability for the approved dates. The system shall automatically scan the queue for any other active Pending Approval requests for this vehicle that overlap with these newly locked dates. Any overlapping requests shall be automatically transitioned to the Approval Rejected state (Auto-declined due to calendar conflict). The system shall notify the affected competing renters, refund any active holds, and dynamically remove their cards from the Host's "Pending" tab to prevent duplicate acceptance actions.

FR-ACS-HBM-3.1.1.3 "Request Verification" Action:

Display Condition: This secondary action button shall ONLY be visible if the Renter's identity status is currently "UNVERIFIED".

Action: Clicking this button shall trigger an automated system notification (Push/Email) to the renter, reminding them to complete their driving license verification.

State Persistence: Clicking this button does NOT accept or reject the booking; the booking remains in the "Pending Approval" state, allowing the Host to wait for the renter to verify before making a final decision.

FR-ACS-HBM-3.1.1.4 Renter Profile Anomaly Lock (Edge Case): If the associated renter profile evaluates to a deleted or deactivated state (triggering the fallback profile defined in FR-ACS-HBM-2.2.3), the system shall enforce the following strict action locks to prevent invalid transactions:

Accept Booking Constraint: The "Accept booking" button shall transition to a strictly disabled, non-interactive state.

Warning Banner: The system shall display a prominent inline red warning banner directly above the action buttons reading exactly: "This renter profile is no longer active. You cannot accept this booking request. Please reject the request to release your calendar slots or contact Support."

Permitted Actions: The "Reject booking" and "Contact Support" buttons shall remain fully enabled and interactive, allowing the host to clear their inventory calendar or seek assistance.

FR-ACS-HBM-3.1.1.5 Anti-Double Submit & Idempotency Constraint (Accept / Reject): Upon the host clicking either the "Confirm Acceptance" or "Confirm Rejection" action button within the confirmation modal, the system shall immediately transition the triggered button into a disabled, non-interactive loading state (e.g., displaying a loading spinner).

Frontend Constraint: The UI must strictly lock the button state until a success or failure response is received from the server.

Backend Constraint (Idempotency): To prevent duplicate database mutations, overlapping calendar inventory releases, or duplicate audit logs, the backend shall enforce an idempotency key check for the transaction. The system shall actively intercept and completely ignore any rapid, redundant physical clicks or duplicate network payloads while the initial request is resolving.

FR-ACS-HBM-3.1.2  A pending booking request has a maximum processing time limit before it automatically expires, which is configured dynamically in the CMS.

If a host attempts to tap "Accept" or "Decline" on a request that has already expired or has been canceled by the renter, the system shall abort the database mutation, display a clear warning toast reading "This booking request is no longer active.", and automatically refresh the dashboard pool.

FR-ACS-HBM-3.1.2.1 Optimistic Locking & Concurrent Mutation Handling: To prevent backend race conditions where a Renter cancels a request at the exact same millisecond a Host accepts or rejects it, the system shall implement Optimistic Concurrency Control (e.g., record versioning or strict state-matching).

Backend Constraint (State/Version Check): Upon receiving the Host's "Accept" or "Reject" mutation payload, the backend shall evaluate the current version or state of the booking record in the database. If the record has already been modified by a concurrent transaction (e.g., transitioned to 'Canceled by Renter' 50ms earlier), the backend shall abort the Host's transaction, prevent any overlapping commits, and return a state-conflict error.

Frontend Resolution: The frontend shall intercept this conflict error, strictly prevent any UI progression to the "PENDING RENTER PAYMENT" state, instantly revert the button's loading state, and display the warning toast reading exactly: "This booking request is no longer active." The system shall then automatically refresh the dashboard pool to reflect the true database state.

FR-ACS-HBM-3.1.3 Utility Communications Link: A persistent secondary utility anchor link reading exactly "Contact Support" remains functional across all lifecycle phases to provide a direct communication channel to the administration team.

FR-ACS-HBM-3.2 Pending Renter Payment

Header Status: The system shall display a status badge reading "PENDING RENTER PAYMENT" at the top of the booking details screen.

Action in the Trip Summary: No booking action buttons shall be displayed during this phase.

Status Transition

If the renter completes payment successfully, the booking shall automatically transition to the Check-in phase.

If the payment fails or the payment window expires before successful capture, the booking shall strictly NOT transition to "Finished". Instead, it shall automatically transition to the terminal state "Payment Failed" or "Payment Expired".

Inventory Release: Upon reaching this terminal state, the system shall instantly release the vehicle's temporary calendar hold, returning the dates to public availability.

The Host shall receive an automated notification when either the successful payment or the payment expiration event occurs.

The Host shall receive a notification when either event occurs.

## FR-ACS-HBM-4 Trip Lifecycle Phase 2: Check-in

FR-ACS-HBM-4.1 State Transition Entry Trigger: The workspace tracker state shifts to Check-in automatically upon confirmation of successful renter payment. The layout engine shall strictly remove only the pending-specific action buttons (e.g., "Accept" and "Reject") from the active viewport. The persistent "Contact Support" utility link (as defined in FR-ACS-HBM-3.1.3) shall strictly NOT be wiped and must remain continuously visible and functional. The system shall then push the workflow view into the Check-in layout.

FR-ACS-HBM-4.2 Host Key Exchange & Liability Acknowledgement (Hard Control) Before the trip can officially transition to the "In-progress" phase, the system requires the Host to manually confirm the key handover.

FR-ACS-HBM-4.2.1 Standard Handover (Verified Renter): If the renter is "VERIFIED", the Host simply clicks the "Confirm Key Exchange & Start Trip" button to activate the trip.

FR-ACS-HBM-4.2.2 Exception Handover (Unverified Renter & Mandatory Liability Disclaimer): If the Host decides to proceed with the handover while the Renter's system status is still "UNVERIFIED", the system shall intercept the "Confirm Key Exchange" action and pop up a strict Liability Acknowledgment Model.

Modal Content: The modal shall display a mandatory checkbox with the following legal disclaimer: "I acknowledge that ArcShare has not electronically verified this renter's driving license. I confirm that I have physically inspected the renter's original driving documents, matched them to the booking details, and I assume full responsibility and liability for the decision to hand over the vehicle."

Hard Control: The primary "Start Trip" button inside the modal shall remain strictly disabled (locked) until the Host actively ticks the checkbox.

Audit Logging: Upon submission, the backend system shall permanently record the Host ID, Booking ID, and the exact Timestamp of this acknowledgment into the database audit log for legal and compliance tracking.

FR-ACS-HBM-4.3 Check-in Workspace Layout & Display States The "Check-in layout" is not a transient state; it is a persistent holding workspace that dynamically updates based on the Renter's check-in progress. The layout shall render the following distinct states:

FR-ACS-HBM-4.3.1 State A - Awaiting Renter Check-in:

Banner: The system shall display a neutral informational banner reading exactly: "Awaiting Renter Check-in. The trip will begin once the renter uploads their condition photos and odometer reading."

Actions: No primary operational buttons shall be displayed. The persistent "Contact Support" button remains active.

FR-ACS-HBM-4.3.2 State B - Check-in Overdue (Exception State):

Trigger: If the scheduled trip start time passes and the 1-hour grace period elapses without a successful renter check-in.

Banner: The system shall replace the default banner with a high-visibility amber/red warning banner reading exactly: "Action Required: Check-in Overdue. The renter has not completed the check-in process. Please contact the renter or Support."

FR-ACS-HBM-4.3.3 State C - Awaiting Key Exchange (Renter Submitted):

Trigger: Immediately after the renter successfully submits their check-in photos and starting odometer reading.

Renter Evidence Panel: The workspace shall dynamically expand to display a grid of the renter's uploaded check-in photos and the submitted starting mileage for the host's review.

Banner: The system shall display a green action banner reading exactly: "Renter has completed check-in. Please verify the renter's physical identity documents and confirm the key handover to start the trip."

Primary Action Button: A prominent primary button labeled "Confirm Key Exchange & Start Trip" shall be rendered. Clicking this button triggers the liability acknowledgment flow (defined in FR-ACS-HBM-4.2) and subsequently transitions the booking fully into the "In-progress" phase.

FR-ACS-HBM-4.4 "Check-in Photos" Display Widget Immediately upon the renter's submission of check-in data (triggering State C in FR-ACS-HBM-4.3), the system shall instantiate an isolated, grid-structured container titled exactly "Check-in Photos". This component shall display the row of media assets uploaded by the renter, capped with an interactive overflow badge parameter reading exactly "+[X] More".

FR-ACS-HBM-4.4.1 "Check-in Photos" Container: The viewport must display an isolated, grid-structured container titled exactly "Check-in Photos". This block injects a row of media assets uploaded by the renter, capped with an interactive overflow badge parameter reading exactly "+[X] More".

FR-ACS-HBM-4.4.2 "Mileage at Check-in" Widget: A dedicated metrics widget titled exactly "Mileage at Check-in" must render a high-visibility structural overlay tracking the starting odometer status string captured prior to key hand-off.

FR-ACS-HBM-4.5 "Mileage at Check-in" Display Widget Concurrently with FR-ACS-HBM-4.4, but acting as a strictly independent UI component, the system shall instantiate a dedicated metrics widget titled exactly "Mileage at Check-in". This widget must render a high-visibility structural overlay tracking the starting odometer integer submitted by the renter for the host's review prior to key hand-off.

FR-ACS-HBM-4.6 Host-Initiated Cancellation Action (Pre-Trip) In accordance with the cancellation policy defined in FR-ACS-HCL-1, the system shall allow the Host to cancel a confirmed booking directly from the Check-in workspace prior to the renter's check-in submission.

Visibility Condition: The system shall display a secondary "Cancel Booking" action button within the Check-in layout. This button shall strictly remain visible and interactive ONLY during State A - Awaiting Renter Check-in and State B - Check-in Overdue (as defined in FR-ACS-HBM-4.3). Immediately upon the renter successfully submitting their check-in evidence (transitioning to State C - Awaiting Key Exchange), this button shall be permanently hidden or disabled, as mid-trip cancellations must be routed to Support.

Confirmation Flow: Clicking the "Cancel Booking" button shall intercept the active workflow and trigger the Host Cancellation summary modal (defined in FR-ACS-HCL-1), explicitly detailing the applicable penalty tier (e.g., $25, $50, or $100 + listing demotion) based on the exact time remaining until the scheduled trip start.

Post-Cancellation Result: Upon the Host confirming the cancellation action, the backend shall instantly transition the booking to the terminal state "Cancelled by Host", execute the financial penalty deduction, automatically release the vehicle's calendar dates back to public availability, and transition the Host's viewport to the Archival Cancelled State (defined in FR-ACS-HCL-3).

## FR-ACS-HBM-5 Trip Lifecycle Phase 3: In-progress

FR-ACS-HBM-5.1 State Transition Entry Trigger: The active tracking pipeline shall automatically shift to the "In-progress" database tracking index node immediately after the renter successfully uploads the mandatory check-in photo metadata streams and submits the starting odometer reading.

FR-ACS-HBM-5.2 State Transition Exit Trigger: The asset instance remains permanently locked inside the "In-progress" database state machine configuration until the temporal trigger is met (specifically, when the system clock crosses exactly 30 minutes before the chronological check-out target timestamp, aligning strictly with the entry trigger defined in FR-ACS-HBM-6.1), or a telematics drop-off tracking packet drops over the network.

FR-ACS-HBM-5.3 Persistent Evidence Display: The "Check-in Photos" container and "Mileage at Check-in" widget (initially rendered and defined in FR-ACS-HBM-4.4) shall remain persistently visible on the viewport layout throughout the entire "In-progress" phase. The system shall permanently lock these components in a strict read-only state to serve as an immutable reference for the Host during the active trip.

FR-ACS-HBM-5.4 Persistent Mileage Evidence: The "Mileage at Check-in" widget (instantiated in FR-ACS-HBM-4.5) shall remain persistently visible independently from the photo container. It shall be locked in a strict read-only state to serve as an immutable reference for the Host during the active trip.

FR-ACS-HBM-5.5 Check-in Photo / Mileage Load Failure: If a network database or repository layer error corrupts or prevents the original trip start media files or telemetry vectors from loading during compilation:

The "Check-in Photos" asset gallery container layout shall render a desaturated placeholder block containing a systemic error icon and display sub-text reading exactly: "Check-in media validation unavailable."

The "Mileage at Check-in" numeric value text string field shall fall back to an isolated placeholder string reading exactly: "Odometer unmapped".

## FR-ACS-HBM-6 Trip Lifecycle Phase 4: Check-out

FR-ACS-HBM-6.1 State Transition Entry Trigger & Preconditions:

Temporal Trigger & State Precondition: The active workspace pipeline shall transition into the "Check-out" tracking block ONLY when both of the following conditions are met: (1) The system clock crosses exactly 30 minutes before the chronological check-out target timestamp defined in the booking contract, AND (2) The booking currently resides strictly in the "In-progress" phase (confirming the vehicle was successfully handed over).

Exception Handling (Renter No-Show Interception): If the system clock reaches the Check-out temporal trigger but the booking is still residing in the "Check-in" phase (i.e., the renter never uploaded check-in evidence and the trip never started), the system shall strictly intercept the transition to Check-out. Instead, the system shall automatically transition the booking to the terminal state "Cancelled (Renter No-show)", permanently lock the trip, and execute the No-show penalty forfeiture protocol defined in FR-ACS-RCL-1.1.

FR-ACS-HBM-6.2 Check-out Evidence Display: The viewport must display an isolated container titled exactly "Check-out Photos" rendering the media assets uploaded by the renter upon return. A dedicated metrics widget titled "Mileage at Check-out" must render the ending odometer reading.

FR-ACS-HBM-6.3 Issue Dispute Action: The action layout layer must inject a high-visibility red utility action control button reading exactly: "Report Issue". Clicking this element must initialize a damage/policy variance claim ticket payload routing directly to support channels.

FR-ACS-HBM-6.4 No Manual Confirmation: The system shall strictly NOT render any "Confirm Return" or "Complete Trip" buttons. The trip closure relies entirely on the renter's submission.

## FR-ACS-HBM-7 Trip Lifecycle Phase 5: Finished

FR-ACS-HBM-7.1 State Transition Entry Trigger: The transaction state machine shall automatically mutate to the terminal "Finished" phase immediately upon the renter successfully submitting the check-out evidence (photos and odometer reading).

FR-ACS-HBM-7.2 Trip Finished Notice: Within the Trip Summary card, the system shall inject a dedicated status text block reading exactly: "Trip Finished. The trip was completed at [Date, Time]. You have 24 hours to report any issues from the trip completion time.".

FR-ACS-HBM-7.3 Persistent Dispute Action: The red "Report Issue" button shall remain persistent and fully interactive on the screen during the strict 24-hour post-trip window. Open disputes shall not block the vehicle's availability for future bookings.

FR-ACS-HBM-7.4 Archival State: Besides the dispute action, the interface sets all configuration components, line breakdowns, financial ledger rows, and media slots into an uneditable, immutable archival state view.

# Summary Table

| Field | Requirement | Error Trigger |
|---|---|---|
| Phase 1: Pending (Approval & Payment) | Booking request initially requires Host approval. Upon Host acceptance, transitions to 'Pending Renter Payment' awaiting the renter to manually complete the checkout invoice before moving to Check-in. | Payment Expired: If the renter fails to pay within the allotted time window, the booking is automatically cancelled and dates are unblocked. |
| Phase 2: Check-in | Transitions the workspace automatically into the Check-in layout upon successful payment capture. | (N/A) |
| Phase 3: In-progress | Automatically shifts to "In-progress" after the renter submits check-in evidence. Removes any requirement for manual host key-exchange confirmation. | Media Load Failure: If check-in media or telemetry fails to load, renders a desaturated placeholder reading "Check-in media validation unavailable" and "Odometer unmapped". |
| Phase 4: Check-out | Transitions to "Check-out" strictly 30 minutes before the scheduled trip end time. Injects a high-visibility red "Report Issue" action button. | (N/A) |
| Phase 5: Finished | Closes the trip automatically upon renter check-out submission (Host confirmation strictly NOT required). Enforces a 24-hour dispute window and sets UI to a read-only archival state. | (N/A) |

# ✅ Host Cancellation

# Software Requirements Specification: Host Cancellation

The Host Cancellation feature allows the host to self-initiate a booking cancellation directly from the trip details interface. Upon execution, it dynamically opens a cancellation summary modal detailing any applicable fees based on a 24-hour pre-trip threshold, presents a clear financial breakdown of the estimated refund, and handles post-cancellation status routing upon user confirmation.

| Attribute | Details |
|---|---|
| Actor | Renter |
| Trigger | The system shall render the trip details interface when the renter triggers: Clicking the "Cancel the booking" control element within the active Trip Details workspace. |

### FR-ACS-HCL-1 Cancellation Policy & Penalties

Cancellation Availability: Hosts may cancel a confirmed booking prior to the renter's check-in. Cancellations after check-in or after the trip starts are strictly blocked in-app and must be routed to Support as an incident.

Tiered Penalty System: Host cancellations are subject to the following penalties based on the time remaining until the scheduled trip start:

> 7 days before the trip starts: $25 penalty fee + rating impact.

24 hours to 7 days before the trip starts: $50 penalty fee + rating impact + listing demotion for 7 days.

< 24 hours before trip start: $100 penalty fee + rating impact + listing demotion for 30 days.

Suspension Rule: If a host accumulates 3 cancellations within a rolling 90-day period, the system shall automatically suspend the listing pending Trust & Safety review.

### FR-ACS-HCL-2 Renter View (Cancelled State)

When a booking is cancelled (by either the Host or Renter), the Renter's Trip Details screen shall transition to an immutable cancelled state.

FR-ACS-HCL-2.1 Cancellation Alert Banner: The system shall inject a high-visibility yellow alert banner at the top of the viewport displaying an alert icon and the text: "Trip Cancelled. This trip has been cancelled. A refund of [Amount] has been processed to your original payment method."

FR-ACS-HCL-2.2 Trip Summary Modifications: The financial ledger card shall update to display the final cancellation math:

A new line item labeled "Cancellation Time" showing the exact timestamp (e.g., Oct 12, 11:30 AM).

A new line item labeled "Cancellation Fee" (displays $0.00 if host cancelled, or the applicable penalty if renter cancelled).

A highlighted total row labeled "Total Estimated Refund" matching the processed refund amount.

FR-ACS-HCL-2.3 Payment Method State: The saved payment method row within the summary card shall render a red "CANCELLED" status badge.

FR-ACS-HCL-2.4 Rebooking Action: The primary action button shall be updated to a blue button labeled exactly "Rebook the vehicle", allowing the renter to initiate a new search or booking for the same asset.

### FR-ACS-HCL-3 Host View (Cancelled Booking Detail)

When a booking is cancelled, the Host's Booking Details screen shall transition to an archival state containing specific financial and calendar resolution components.

FR-ACS-HCL-3.1 Calendar Inventory Resolution & Alert Banner: When the booking transitions to a Cancelled state, the system shall resolve the vehicle's calendar inventory based on the exact actor who initiated the cancellation, enforcing the following behavior matrix:

FR-ACS-HCL-3.1.1 Renter-Initiated Cancellation (Auto-Release):

Action: The system shall automatically unblock the dates and return them to public availability.

Host UI Banner: The system shall display a green informational banner reading exactly: "Calendar Update: The renter cancelled this booking. The dates have been automatically unblocked and are now available for new guests." No action button is rendered.

FR-ACS-HCL-3.1.2 Host-Initiated Cancellation (Auto-Block & Relist):

Action: To prevent sequential booking failures (assuming the cancellation implies a vehicle maintenance issue or host unavailability), the system shall automatically BLOCK the dates.

Host UI Banner: The system shall display a prominent amber notification banner reading exactly: "Calendar Release Alert: The dates for this cancelled booking have been automatically blocked for your protection. Would you like to make them available for new guests?"

Action Button: A primary action button labeled "Relist Dates" shall be provided. Clicking this button immediately unblocks the associated calendar dates for future bookings.

FR-ACS-HCL-3.2 Financial Summary Card: A dedicated financial ledger card shall display the host's payout breakdown:

A status badge reading "CANCELLED" located in the top right corner of the card.

Line items detailing: Gross Booking Value, Cancellation Penalty (dynamically displaying the deducted fee or percentage based on the cancellation reason), and Host Service Fee.

A highlighted total row labeled "Final Payout".

Two secondary action buttons labeled "Download Receipt" and "View Statement".

FR-ACS-HCL-3.3 Reason for Cancellation: A distinct text container block shall display a detailed explanation of why the trip was cancelled (e.g., "Guest contacted support citing a flight cancellation...") and the exact processing timestamp (e.g., "Processed on Oct 24, 2024 at 14:22 UTC").

FR-ACS-HCL-3.4 Archival Status: The system shall display a footer note reading exactly: "This booking record has been archived for tax and compliance purposes." The primary communication button on the right-hand summary card shall be updated to "Contact Support regarding this booking".

# Summary Table

| Field | Requirement | Error Trigger |
|---|---|---|
| Cancellation Penalties | Enforces a tiered penalty structure for Host cancellations (>7 days: $25; 24h-7 days: $50 + demotion; <24h: $100 + demotion). | Suspension Rule: If a host accumulates 3 cancellations within a 90-day rolling period, the system automatically suspends the listing pending Trust & Safety review. |
| Renter View (Cancelled) | Renter UI updates to an immutable state with a yellow alert banner. The ledger dynamically recalculates final refunds and fees. Provides a "Rebook the vehicle" action. | (N/A) |
| Host View (Cancelled) | Host UI archives the booking, details the applied cancellation penalty line items, and explicitly displays the exact processing timestamp and reason. | (N/A) |
| Calendar Release | Automatically blocks the dates of a cancelled booking to prevent overlaps, and prompts the Host with a banner to "Relist Dates" to manually unblock them. | (N/A) |

# ✅ Host Financial Management

# Software Requirements Specification: Host Financial Management

| Attribute | Details |
|---|---|
| Actor | Host |
| Trigger | The system shall render Financial Management interface when the user triggers Clicking the “Financial Management" navigation container |

## FR-ACS-FIN-1 Earnings Summary

FR-ACS-FIN-1.1 Interactive Data Visualization Engine

FR-ACS-FIN-1.1.1 Metric Properties Mapping:

Primary Visual Metric: Net Earnings—represented via solid, high-emphasis vertical blue column elements.

Secondary Visual Metric: Platform Fees—visualized as desaturated grey backdrop indicator frames bounding the respective time blocks.

FR-ACS-FIN-1.1.2 The system shall expose toggle tabs for time-series filtering:

The chart component layer shall shall exclusively provide macro time-series filters structured around two contextual parameters:

Month Selection: A localized dropdown component allowing the selection of a explicit Month/Year matrix block.

Year Selection: A dropdown control allowing the aggregation of an entire fiscal Year.

System Constraint: All dynamic bar charts , operational metrics, and invoice data panels across this module shall   compute synchronously based on this calendar filter selection, completely omitting short-term weekly or daily timeframe tracking tabs.

FR-ACS-FIN-1.1.3 A Download CSV Report action trigger shall compile the current filtered chart dataset into a flattened, downloadable CSV ledger file.

FR-ACS-FIN-1.2 Real-Time Balance Component The upper right panel region of the dashboard shall display a high-visibility container labeled precisely as AVAILABLE FOR PAYOUT.

Calculation & Strict Preconditions: This balance displays the aggregated net currency currently settled in the platform escrow account. To be included in this calculation query, the funds must strictly satisfy ALL of the following criteria:

Cleared Review Window: The funds must have successfully passed the exact 24-hour Post-Trip Review Window (as explicitly defined in FR-ACS-FIN-2.1.2).

Commission Cleared: The funds must be completely cleared of all platform commissions and fees.

No Active Disputes: The specific transaction must carry zero active dispute claims.

Exclusion of Reserved Funds: The system must strictly subtract the withheld Reserved Funds (Rolling Hold) from the total available balance (as defined in FR-ACS-FIN-5.3).

Zero Risk-Isolation Locks: The funds must not carry any "Risk-Isolation Locks".

Definition: A Risk-Isolation Lock is a database flag (is_locked = true) triggered either automatically by the platform's fraud detection engine or applied manually by an Admin pending investigation.

UI Display: If a transaction is under a risk-isolation lock, the affected funds are excluded from the available balance, and the system shall render a red "On Hold" badge next to the transaction in the ledger, along with a tooltip explaining the reason (e.g., "Funds on hold pending security review").

Action Trigger: Clicking "Go to Payouts ->" routes the host directly to the FR-ACS-FIN-4 Payouts screen.

FR-ACS-FIN-1.3 Fleet Operational Metrics The lower baseline layout row metrics card component shall track three side-by-side time-filtered operational fleet parameters:

Total Trips Card: Displays a non-zero absolute tracking integer calculating all vehicle rental agreements that reached an ongoing or finalized state within the selected timeframe window. This integer must be appended with a percentage velocity tracking indicator compared to the previous chronological interval (e.g., +12% vs last week).

Utilization Rate Card: Renders the computed performance optimization index of the host's active vehicle listings, displayed strictly as a percentage (%). The system shall calculate this metric using the following mathematical formula and data constraints:

Formula: Utilization Rate = (Total Booked Vehicle-Days / Total Available Vehicle-Days) × 100%

Numerator (Total Booked Vehicle-Days): The aggregated sum of days all vehicles in the host's fleet were actively booked and executing a trip during the selected time period.

Denominator (Total Available Vehicle-Days): The aggregated sum of days the vehicles were active on the platform during the selected time period. This calculation strictly excludes any days manually blocked by the host (e.g., for maintenance or personal use).

Mid-Period Activation Rule: If a vehicle is newly listed or activated mid-period, its "Available Vehicle-Days" shall be counted strictly starting from its exact activation date, not the beginning of the calendar period.

The layout appends a month-over-month context delta indicator string directly below the percentage value (e.g., -4% vs last month).

Distance Card: Displays the cumulative mileage traveled across the host's shared fleet. This component pulls its metrics from the telematics odometer check-in and check-out event log schema and enforces the inclusion of the subtext label string precisely as: "Vehicle average per trip.".

FR-ACS-FIN-1.4 Itemized Earnings Breakdown Panel The component acts as a read-only accounting receipt ledger for the active billing cycle. It shall follow a strict calculation structure:

Line Item 1 Gross Fare (Pre-Trip): The absolute total gross amount comprising the Base Trip Fee, Trip Fee, Pickup Fee, and applicable Tax (strictly mirroring the Gross Fare definition in FR-ACS-FIN-3.3).

Line Item 2 ArcShare Platform Fee: Automatically subtracts the platform operational fee. The calculation shall strictly execute the formula: Platform Fee = (Gross Fare - Tax) × Platform Fee Rate. The Platform Fee Rate (%) shall be dynamically fetched from the CMS configuration (as explicitly defined in FR-ACS-FIN-3.3).

Line Item 3 Post-Trip Reimbursements: Aggregated pass-through earnings settled after vehicle check-out (Tolls, Over-mileage fees, Incidentals) passed to the host at a 100% weight.

Terminal Total: Net Earnings: Displays the final resulting take-home yield output (Gross Fare - ArcShare Platform Fee + Post-Trip Reimbursements).

## FR-ACS-FIN-2 Transaction History

FR-ACS-FIN-2.1 Transaction Master Table Layout

FR-ACS-FIN-2.1.1 The system shall display a real-time tabular history stack filtered by date ranges, featuring search text field optimization (Search by vehicle title, Trip ID) and an asynchronous Export CSV/Excel button.

FR-ACS-FIN-2.1.2 Table Data Column Mapping:

Date: Date: The exact timestamp mapping to the Renter Check-out Timestamp (the exact moment the renter returns the vehicle via the app and completes the drop-off checklist). This event initiates the platform’s 24-hour Post-Trip Review Window.

Vehicle: Displays Vehicle Name and active License Plate registration.

TripID: Clickable primary key string wrapping the entire booking context.

Status: Reflects the Financial Lifecycle State of the transaction (Approved, Disputed, Pending_Review, Finished).

Net Earnings: Final individual trip payout line item.

FR-ACS-FIN-2.2 Financial State Triggers

| Transaction State | Triggers | Action |
|---|---|---|
| Pending_Review | Automatically initialized the exact millisecond a renter executes a successful check-out workflow | The trip earnings are placed on hold during the post-trip review period and are not available for payout. |
| Approved | Triggered strictly when the 24-hour post-trip review period expires without any host claims. | The system calculates the final net earnings after deducting platform fees and applying any approved post-trip adjustments. The earnings are then moved to the Host's Available for Payout balance. |
| Disputed | Triggered when the host submits a claim (e.g., damage, tolls, fuel, cleaning, or late return) during the post-trip review period. | The disputed amount is placed on hold and cannot be paid out until the claim is resolved or closed. The remaining clean portion of the earnings is released on schedule (strictly aligning with the partial-hold policy defined in FR-ACS-MDR-7.2). |
| Finished | Triggered when the approved earnings have been successfully paid out to the Host. | The transaction is marked as completed and displayed as a historical payout record. |

FR-ACS-FIN-2.2.1 Transaction Audit View

Clicking event trigger on any Trip ID string inside the master grid shifts the layout layer, opening an expanded sub-ledger panel called the Transaction History Details (FR-ACS-FIN-3)

## FR-ACS-FIN-3 Transaction History Details

FR-ACS-FIN-3.1 Interaction Flow & Navigation Model

Trigger Event: Clicking the Trip ID primary key within the master Transaction Ledger table shall shift the viewport context from the master list table view into a detail container.

A persistent backward navigation button labeled “<- Back to Transactions” shall reside at the top-left section of the screen layout.

Clicking this node safely clears the explicit trip detail context from memory and rolls the viewport state back to the active master table layer.

FR-ACS-FIN-3.2 Asset Identification Panel

Trip Context Headers: Renders the static database unique identifier “TRIP ID” as a primary text node alongside the active lifecycle state badges.

Action Container: Exposes a prominent “Export Receipt” button to trigger a local PDF template download layout scheme.

Asset Metrics Block: Renders high-resolution asset metadata structured into localized descriptive items:

Asset Info: Combines the production year, asset make, asset model, and localized license registration properties exactly as: [Vehicle Make] [Vehicle Model] ([Vehicle Year]) stacked above License: [Plate ID].

Renter Node: Renders the name of the renter profile.

Trip Period Node: Displays rental duration boundaries and total day counts (Jun 19 - Jun 22 (3 Days)).

FR-ACS-FIN-3.3 Itemized Financial Panel

The core structural component maps out a read-only mathematical ledger table mapping out the absolute waterfall equations:

Gross Fare Row: The system shall display the Gross Fare total together with its itemized pricing breakdown.

The Gross Fare total shall be displayed on the parent row: Gross Fare = Base Trip Fee + Trip Fee + Pickup Fee + Tax

The following line items shall always be displayed:

Base Trip Fee: Vehicle daily rate × booked trip duration.

Trip Fee: Platform booking fee.

Pickup Fee: Additional fee for the selected pickup or delivery location.

Tax: Applicable taxes charged during checkout.

ArcShare Platform Fee: The system shall display the ArcShare Platform Fee deducted from the Host's earnings.

The Platform Fee shall be calculated as: Platform Fee = (Gross Fare - Tax) × Platform Fee Rate

The Platform Fee Rate (%) shall be configurable through the CMS.

Rate Snapshot Rule (Immutable Ledger): While the Platform Fee Rate (%) is configurable through the CMS, the system shall strictly capture a hard snapshot of the active CMS rate at the exact millisecond the trip transitions into the Pending_Review state (triggered upon successful renter check-out). This snapshot rate must be permanently locked into the transaction record. All subsequent renderings of the Transaction Details or Earnings Summary screens must compute using this immutable snapshot, strictly ignoring any future rate changes made in the CMS.

Post-Trip Reimbursement: The system shall display any post-trip financial adjustments applied after the trip is completed.

The Post-Trip Reimbursement total shall be calculated as the sum of all approved reimbursement items and displayed above the itemized breakdown.

The following information shall be displayed for each reimbursement item:

Reimbursement Type: The issue category submitted through the Report Issue process (e.g., Tolls, Fuel, Cleaning, Damage).

Amount: The approved reimbursement amount charged for the item.

Total Net Earnings: The system shall display the Host's final earnings after all fees and approved post-trip reimbursements have been applied:

Total Net Earnings = Gross Fare - ArcShare Platform Fee + Post-Trip Reimbursement

FR-ACS-FIN-3.4 Payment Gateway Destination

The detail layout view must integrate a dedicated card element labeled precisely as Payment Method.

Interface Requirements: This component pulls tracking records from the payout engine, displaying the targeted financial institute name (e.g., CHASE) alongside the explicit string copy: Paid to Stripe, backed by a solid blue circle verification checkmark icon.

## FR-ACS-FIN-4 Payout

FR-ACS-FIN-4.1 Available for Payout Dashboard

FR-ACS-FIN-4.1.1 Balance Display: The system shall display the exact "Available for Payout" balance, representing the aggregated net currency that has successfully cleared the mandatory post-trip review holding period and is ready for withdrawal.

FR-ACS-FIN-4.1.2 Scheduled Transfer Info: Directly below the balance, the system shall display the Next transfer schedule (e.g., "Tuesday, June 30 (Weekly)") and the Target destination bank account with masked digits (e.g., "Chase Bank •••• 4567").

FR-ACS-FIN-4.1.3 Instant Payout Action: The system shall provide a primary action button labeled exactly "Request Instant Payout". Clicking this allows the Host to manually trigger an immediate funds transfer to their default bank account, subject to standard instant payout fees.

FR-ACS-FIN-4.2 Linked Accounts Management

FR-ACS-FIN-4.2.1 Linked Accounts List: The viewport shall render a "Linked Accounts" container displaying all active bank accounts associated with the Host's Stripe profile. Each card must display the bank institution name and masked account digits.

FR-ACS-FIN-4.2.2 Default Designation: The system shall enforce that exactly one bank account is marked with a blue "DEFAULT" badge. This account serves as the target for the automatic scheduled transfers.

FR-ACS-FIN-4.2.3 Set Default Action: For non-default accounts, the system shall provide an interactive text link reading "SET DEFAULT". Clicking this instantly transfers the default routing status to the selected account.

FR-ACS-FIN-4.2.4 Add New Account: A button labeled "+ Add New Bank Account" shall be anchored at the top right of the section. Clicking this launches the secure Stripe Financial Connections workflow to add new routing details.

FR-ACS-FIN-4.3 Payout Failure Handling

FR-ACS-FIN-4.3.1 Failure Alert Card: If a scheduled or instant payout fails (e.g., due to invalid bank details), the funds shall be returned to the Available Balance. The system must immediately inject a high-visibility red alert card at the top of the viewport reading exactly: "Payout Failed. Your last payout of [Amount] was failed. Please update your bank details.".

FR-ACS-FIN-4.3.2 Resolution Routing: The alert card shall feature a primary red action button labeled "Go to Payout Method ->". Clicking this navigates the Host directly to the bank update workflow to resolve the routing issue. Future automatic payouts remain paused until details are re-verified.

FR-ACS-FIN-4.4 Payout History Ledger

FR-ACS-FIN-4.4.1 History Table: The screen shall display a tabular "Payout History" list containing recent payout transactions.

FR-ACS-FIN-4.4.2 Columns & Data: The table must map the following column headers: Date, Amount, Destination, Stripe ID, and Status.

FR-ACS-FIN-4.4.3 Status Badges: The Status column shall utilize color-coded badges: a green badge for "Completed" transactions and a red badge for "Payout Failed" transactions.

FR-ACS-FIN-4.4.4 Full History View: A centered hyperlink reading "View full payout history ->" shall be anchored at the bottom of the table to allow the Host to access older transaction records.

## FR-ACS-FIN-5 Reserve & Rolling Hold Policy

To mitigate financial risk, chargebacks, and potential liabilities, the platform shall enforce a dynamic reserve policy via Stripe Connect.

FR-ACS-FIN-5.1 Reserve Implementation: The system shall automatically withhold a configured percentage (e.g., 10%) of the Host's net earnings from each payout transaction, placing it into a rolling reserve hold within their Stripe Connect account.

FR-ACS-FIN-5.2 Rolling Release: Funds held in the reserve shall automatically be released to the Host's Available Balance on a rolling temporal schedule (e.g., 30 days after the original transaction date), provided no chargebacks or critical disputes are raised against those specific funds.

FR-ACS-FIN-5.3 Host UI Visibility: The Financial Dashboard shall display a dedicated informational row item labeled "Reserved Funds (Rolling Hold)", showing the total amount currently locked in the reserve. This amount is strictly excluded from the "Available for Payout" balance.

# Summary Table

| Field | Requirement | Error Trigger |
|---|---|---|
| Earnings Summary & Balance | Displays Net Earnings, Platform Fees, and the exact "Available for Payout" balance (funds that cleared the 24-hour post-trip review). | (N/A) |
| Transaction History & States | Logs all transactions with distinct states (Pending_Review, Approved, Disputed, Finished). Post-trip review holds funds for strictly 24 hours. | Disputed: If a Host files a claim within 24h, the system pauses the payout strictly on the disputed amount only, releasing the remaining clean portion to the Host. |
| Linked Accounts Management | Displays linked bank accounts via Stripe Financial Connections. Enforces exactly one account marked as the "DEFAULT" destination. | Stripe Linking Failure: If Stripe connection fails, keeps existing accounts unchanged and displays "Unable to link your bank account. Please try again." |
| Payout Execution | Supports automatic Scheduled Payouts (no fee) to the Default account, and manual Instant Payouts (1% fee, min $0.50). | Payout Failure Alert: If a payout fails, returns funds to Available Balance, displays a red banner "Payout Failed", and pauses future automatic payouts until re-verified. After 3 fails, flags account for Admin review. |

# ✅ Notification

# Software Requirements Specification: Notification

The ArcShare Notification Center serves as the centralized, real-time inbox for all system-generated alerts and activity-based messages tailored for cross-platform car-sharing operations. To eliminate development overhead and enforce absolute cross-platform consistency, its core architecture, state management, and live delivery logic align perfectly across all user endpoints.

Because an ArcShare user can seamlessly operate as both a fleet provider and a premium marketplace client, the notification system programmatically branches into two major journey domains under a single unified inbox, sorting alerts into specialized, journey-specific business categories:

1. The Host Persona Domain

Booking (e.g., new requests, approval countdowns, cancellation alerts)

Listing (e.g., expired license)

Financials (e.g., payout initializations, statement availability, renewal billing)

Onboarding (e.g., status onboarding)

2. The Renter Persona Domain

Booking (e.g., Trip confirmations, hand-off readiness, active trip milestones)

Payment (e.g., successful charge notifications, card expiration warnings)

Account (e.g., change password request)

Support (e.g., care case ticket updates, refund approvals/rejections)

Safety (e.g., emergency SOS triggers, incident report confirmations)

| Attribute | Details |
|---|---|
| Actor | User (Renter / Host) |
| Trigger | The system shall render the notification  interface when the user triggers: Clicking the bell icon shall navigate the user to the Notification Center screen |

## FR-ACS-NOT-1 Notification

FR-ACS-NOT-1.1 Entry Point — Notification

The system provides persistent access to the Notification Center from all primary screens.

FR-ACS-NOT-1.1.1: The system shall display a bell icon (🔔) in the Header (Notification, Photo Profile.

FR-ACS-NOT-1.1.2: When there are unread notifications, the bell icon shall display a red badge counter showing the total number of unread items (e.g., "3"). The badge shall display "99+" when the count exceeds 99.

FR-ACS-NOT-1.1.3: When all notifications are read, the badge counter shall be hidden or removed entirely.

FR-ACS-NOT-1.1.4: Clicking the bell icon shall navigate the user to the Notification Center screen.

FR-ACS-NOT-1.1.5: The badge counter shall update in real time when new notifications arrive, including while the app is foregrounded, without requiring a manual refresh.

FR-ACS-NOT-1.2 Notification Initialization

When the Notification Center is initialized, the system shall display notification categories based on the user's role.

For Renters, the Notification Center shall display the following tabs:

Alls

Bookings

Payments

Account

Safety

Support Tickets

For Hosts, the Notification Center shall display all Renter notification tabs, plus:

Onboarding

Disputes

Financial

Empty State Fallback: If a user’s entire inbox or a specifically selected category contains zero notifications, the system shall display a centralized empty state illustration placeholder. Below the illustration, it must display the exact bold header: "All caught up!", followed by the subtext: "No notifications yet. We'll let you know when something important happens."

## FR-ACS-NOT-2 Layout & Structure

FR-ACS-NOT-2.1 Hierarchy and Header: The main Notification Center screen view layer shall present a back-arrow indicator header labeled exactly "Notifications", accompanied by a secondary descriptive sub-headline string stating: "Stay informed about your fleet's activity and marketplace updates."

FR-ACS-NOT-2.2 Master Reset Action: The interface shall map a "Mark all as read" action control button element in the top-right corner of the view header. This button acts as a global reset trigger and shall remain visible if one or more unread items exist anywhere in the user's entire inbox (across all categories, regardless of the currently active tab).

FR-ACS-NOT-2.3 Chronological Sorting: Notification rows shall always be rendered in reverse chronological order (most recent timestamp payload coordinates pinned to the top layout margin).

FR-ACS-NOT-2.4 Notification Row Components: Each notification list item shall feature a unified component block layout containing:

Unread State Indicator Dot: A solid colored dot indicator anchored to the absolute left margin of the row element to denote unread database status flags. Displays a Green dot for standard unread alerts, or a Red dot for urgent/compliance warnings (e.g., Impending Expiry). Read notifications shall have no dot indicator.

Category Indicator Icon: A visually distinct icon element mapped directly to the specific alert type schema.

Title String: Bold short text summary of the business transaction (e.g., "New Booking Request: Tesla Model 3").

Timestamp: Right-aligned text indicating the relative time elapsed since the notification was triggered (e.g., "Just now", "5 hours ago", "Yesterday").

Body Copy: A clear description string truncated cleanly to two text lines with an interactive "...more" trailing link if the overflow parameter is tripped.

FR-ACS-NOT-2.5 Pagination Control (Anti-Spam & Loading State): At the absolute bottom of the notification list, the system shall anchor a secondary outline button labeled exactly "Load older notifications". Clicking this button fetches the next chronological batch of notification records.

Idempotency & Loading State: Upon the first valid click, the button shall immediately transition into a disabled, non-interactive loading state (e.g., displaying a loading spinner or text "Loading..."). The system shall strictly intercept and ignore any subsequent duplicate clicks while the API request is pending resolution.

Data Resolution & Deduplication: Upon successful retrieval, the new batch shall be appended to the bottom of the list, strictly maintaining the reverse-chronological order. The frontend shall enforce data deduplication based on unique Notification IDs to prevent rendering duplicated items in the UI.

Scroll Stability: The system shall anchor the viewport scroll position during the DOM update to prevent erratic scroll jumping, allowing the user to smoothly scroll down into the newly loaded items.

Empty State: If no older records exist, this button shall be completely hidden.

## FR-ACS-NOT-3 Notification Categories & Types

FR-ACS-NOT-3.1 To support users who act as both renters and hosts, the Notification Center shall provide category tabs for filtering notifications.

The "All" tab shall be selected by default and display all notifications.

Selecting a category tab shall immediately filter the notification list to display only notifications belonging to the selected category.

FR-ACS-NOT-3.2 The system shall support the following notification categories, each with a distinct icon and color scheme:(Notification details: link)

| Category | Receiver | Icon | Color | Example Notifications |
|---|---|---|---|---|
| Booking | Renter, Host | Calendar / Checkmark | Green (Standard) / Red (Urgent/Overdue) | New Booking Request Received, Booking Confirmed by Host, Trip Started, Check-in Overdue, Late Return Alert. |
| Listing & Compliance | Host | Shield / Car | Red (Action Required) / Green (Success) | Listing Published / Activated, Listing Paused, Vehicle Registration Expiring Soon, Reliability Warning. |
| Payment & Financials | Renter, Host | Banknote / Credit Card | Green (Success) / Red (Failed/Expired) | Payment Successful, Payout Initiated, Payout Failed, Card Expiring Soon. |
| Support & Disputes | Renter, Host | Headset / Alert Triangle | Grey (Neutral) / Red (Urgent) | Support Ticket Created, Ticket Escalated, Dispute Report Submitted, Refund Completed. |
| Account | Renter, Host | User Profile / Lock | Green (Approved) / Red (Locked/Rejected) | Identity Verification Approved, Identity Verification Rejected, Account Locked (Failed Login Attempts). |

## FR-ACS-NOT-4 Notification Item — Read & Detail Interaction

The rider taps a notification to mark it as read and navigate to relevant content.

FR-ACS-NO-4.1: Tapping a notification item shall simultaneously:

Mark the notification as read (unread dot removed; font weight returns to normal)

Navigate the rider to the relevant in-app screen based on notification type:

| Notification Type | Receiver | Navigation Destination |
|---|---|---|
| Booking notification | Renter | Renter Trip Details Management screen |
| Booking notification | Host | Host Booking Details Management screen |
| Payment/Financial notification | Renter/Host | Payment Methods screen / Financial Dashboard |
| Support / Refund notification | Renter/Host | Trip Detail screen / Help Center |
| Account notification | Renter / Host | Account / Profile screen |

FR-ACS-NO-4.2: If the linked content no longer exists the system shall navigate to the closest relevant parent screen and display: "This content is no longer available."

FR-ACS-NO-4.3: Notifications with truncated body text shall display a "...more" link. Clicking a notification opens a dedicated notification detail screen or relevant destination screen.

## FR-ACS-NOT-5 Read / Unread State Management

The system tracks and manages the read state of all notifications.

FR-ACS-NOT-5.1: A notification shall transition from unread to read when:

The user taps the notification item, OR

The user taps "Mark all as read"

FR-ACS-NOT-5.2: Global Read State Execution: Clicking "Mark all as read" shall execute a global state mutation on the backend:

Instantly set all notifications within the user's entire inbox (across all categories, including unloaded/paginated items in the database) to the read state.

Remove all unread dots from any currently rendered notification items on the active interface.

Reset the global bell icon badge counter to zero.

Hide the "Mark all as read" action button from the header.

FR-ACS-NOT-5.3: The read/unread state shall be synced across all of the user's devices — if a notification is read on one device, it shall appear as read on all other logged-in devices within a defined sync interval.

FR-ACS-NOT-5.4: The bell icon badge counter shall decrement in real time as individual notifications are read.

## FR-ACS-NOT-6 Notification Clearing

The user can dismiss or permanently remove individual or all notifications.

FR-ACS-NO-6.1: The rider shall be able to delete individual notifications via a swipe-left gesture on a notification row, revealing a red "Delete" action button.

FR-ACS-NO-6.2: Tapping "Delete" on a notification shall:

Immediately remove the item from the list with an animated slide-out

Display a brief undo toast: "Notification removed." with an "Undo" text button (available for approximately 3 seconds)

FR-ACS-NO-6.3: Tapping "Undo" within the window shall restore the deleted notification to its original position in the list.

FR-ACS-NO-6.4: The rider shall be able to access a "Clear All" option via a top-right overflow menu (⋮) or long-press gesture to delete all notifications at once.

FR-ACS-NO-6.5: Tapping "Clear All" shall display a confirmation dialog: "Clear all notifications? This cannot be undone." with:

"Clear All" red CTA button (confirm)

"Cancel" text link (dismiss)

FR-ACS-NO-6.6: Upon confirming Clear All, all notifications shall be deleted and the screen shall display the empty state.

FR-ACS-NO-6.7: Deleted notifications shall not be recoverable after the 3-second undo window expires.

## FR-ACS-NOT-7 Notification Preferences

The rider controls which notification types they receive.

FR-ACS-NO-7.1: The system shall provide a Notification Preferences screen, accessible from:

The Account screen → Notifications settings row

FR-ACS-NO-7.2: The Preferences screen shall display toggles for the notification.

FR-ACS-NO-7.3: If the rider has disabled device-level push notifications (OS settings), the system shall display a persistent banner at the top of the Notification Center: "Push notifications are disabled. Enable them in your device settings to stay updated." with a "Go to Settings" button.

## FR-ACS-NOT-8 Real-Time Notification Delivery

The system delivers notifications in real time.

FR-ACS-NO-8.1: The system shall deliver notifications via: In-app (Notification Center) — always logged; visible regardless of push settings

FR-ACS-NO-8.2: In-app notifications shall be delivered in real time when the app is foregrounded.

FR-ACS-NO-8.3: When a new notification arrives while the rider is actively viewing the Notification Center, it shall appear at the top of the section without requiring a manual refresh or page reload.

FR-ACS-NO-8.4: Push notifications shall include a deep-link to the relevant in-app screen when tapped from the device lock screen or notification tray.

FR-ACS-NO-8.5: The system shall define a notification retention period (e.g., 90 days). Notifications older than this period shall be auto removed from the center.

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Initialization & Empty State | Initializes the unified feed and dynamically updates real-time alerts. If no notifications exist, it displays the "All caught up!" illustration and predefined subtext. | (N/A - Standard UI state) |
| Category Tabs & Filtering | Filters the feed via unified tabs (All, Bookings, Listing, Disputes, Compliance, Financials, Account). Tabs dynamically render an unread count badge (e.g., Bookings (3)). | (N/A - Standard UI filtering) |
| Item Layout & Pagination | Renders color-coded status dots, dynamic icons, bold titles, relative timestamps, and body copy. Provides a "Load older notifications" button at the bottom of the list. | End of Records: Automatically hides the "Load older notifications" button if no older records exist in the database. |
| Read & Detail Navigation | Tapping an item marks it as read, removes the unread dot, and navigates the user to the relevant in-app destination screen. | Missing Content Fallback: If the linked content no longer exists (e.g., a deleted listing), the system redirects to a safe parent screen with a toast: "This content is no longer available." |
| State Sync & Clearing Actions | Supports "Mark all as read" to clear all unread dots, swipe-to-delete with a 3-second undo, and "Clear All". Read/unread states sync across all logged-in devices in real-time. | (N/A - Data state management) |
| Notification Preferences | Allows users to manage their alert preferences via Account Settings. | Push Disabled Warning: If the system detects OS-level push notifications are disabled, it displays a persistent banner prompting the user to enable them in device settings. |

# ✅ Report Issue

# Software Requirements Specification: Report Issue

In Phase 1 (MVP), ArcShare utilizes a strictly manual damage reporting and dispute resolution workflow. Because AI-based computer vision for damage detection is slated for Phase 2, the system relies on Hosts to manually self-report incidents, submit photographic evidence, and enter requested claim amounts. All vehicle damage claims strictly bypass automated charging and are routed directly to the Admin Operations Team for manual human review and resolution.

## FR-ACS-MDR-1 Entry Point & Timeframes

FR-ACS-MDR-1.1 Access Points: The manual "Report Issue" action button shall be accessible from the active Booking Details screen.

FR-ACS-MDR-1.2 24-Hour Host Dispute Expiration Window: The system shall permit the Host to initiate a Manual Damage Report starting directly from the Check-out phase (as defined in FR-ACS-HBM-6.3). However, to enforce a strict dispute boundary, the system shall initialize a 24-hour expiration countdown timer starting exactly at the timestamp the trip status transitions to Finished (e.g., when the renter submits the check-out form or the auto-checkout grace period expires).

Early Claims (Check-out Phase): Any claim submitted during the Check-out phase is fully valid and does not prematurely trigger the 24-hour countdown.

Expiration: Exactly 24 hours after the Finished timestamp, the "Report Issue" button for financial claims shall be permanently disabled and the trip's dispute window is automatically closed.

FR-ACS-MDR-1.2.1 Server-Side Expiration Validation (Race Condition Prevention): To prevent boundary race conditions (e.g., network latency causing a submission initiated at 23:59:59 to reach the server after the deadline), the backend server shall act as the absolute source of truth for the 24-hour expiration window. If a "Report Issue" payload is received by the server after the exact 24-hour timestamp has elapsed, the backend shall strictly reject the request, prevent any dispute ticket creation, and return a clear UI error prompt reading exactly: "Report submission window has expired."

FR-ACS-MDR-1.3 Vehicle Availability Exemption: Initiating a Manual Damage Report shall strictly NOT block the vehicle's availability for future bookings.

## FR-ACS-MDR-2 UI Layout & Alert Banner

FR-ACS-MDR-2.1 Page Header: The screen shall display a prominent page title reading exactly "Report an Issue" accompanied by the sub-title: "Submit a manual claim for trip #[Trip_ID]. All physical damage claims are routed directly to our Admin Operations Team for review."

FR-ACS-MDR-2.2 Time-Sensitive Alert Banner: (Dynamic Countdown): Directly below the page header, the system shall render a full-width amber/yellow alert banner featuring a clock icon. To accurately reflect the urgency and align with the backend expiration timer (FR-ACS-MDR-1.2), the banner text shall dynamically render based on the active trip phase:

Check-out Phase (Pre-Countdown State): If the trip has not yet transitioned to the Finished state, the countdown has not started. The banner shall display the static instructional text: "Time Sensitive: You have exactly 24 hours after the trip completes to submit a financial claim. Open disputes do not block your vehicle's availability."

Finished Phase (Active Countdown State): Once the trip transitions to Finished and the expiration timer begins, the banner shall display a live, real-time countdown. The text shall dynamically read: "Time Sensitive: You have exactly [HH:MM:SS] left to submit a financial claim. Open disputes do not block your vehicle's availability." (The countdown format shall decrement automatically without requiring a page refresh).

FR-ACS-MDR-2.3 Form Container: The main form elements shall be housed inside a centralized, max-width white card container with a subtle border and soft shadow to distinguish it from the background.

## FR-ACS-MDR-3 Manual Evidence Submission Form (UI & Inputs)

FR-ACS-MDR-3.1 Issue Category (Dropdown): The system shall display a dropdown field labeled "Primary Reason for Report". The placeholder must read "Select a category...". The dropdown shall strictly display the following 7 options as exact UI strings (aligning 1-1 with the Dispute Center filter matrix):

Vehicle Damage

Late Return Fee

Fuel Miscalculation

Tolls & Citations

Standard Cleaning

Deep Cleaning / Smoking

Vehicle Loss

FR-ACS-MDR-3.2 Claim Amount (Number Input): The system shall render a numeric input field labeled "Requested Reimbursement Amount".

UI Constraint: The input box must feature a fixed "$" icon prefix anchored to the left inside the field and a default placeholder of "0.00".

Documentation-Only Rule: This field is strictly OPTIONAL. If the Host leaves this field blank or explicitly inputs 0.00, the system shall classify the submission as a "Documentation Only / Warning" report. No financial holds shall be placed on the Renter's account.

Helper Text: Below the field, display the text: "Claims over $150 per item or $300 total are automatically routed to Admin review."

Input Constraint (Max Ceiling): The system shall enforce a strict maximum numeric limit of $10,000.00 for the claim amount input field. If the host attempts to input a value exceeding this ceiling, the system shall automatically format/cap the value to 10000.00 and display a soft validation tooltip reading: "For severe claims exceeding $10,000 (e.g., total vehicle loss), please submit this maximum report and contact Support immediately."

FR-ACS-MDR-3.3 Incident Description (Textarea): A multi-line text area labeled "Incident Description *" with the placeholder "Please describe the damage or issue in detail...".

UI Constraint (Mandatory): This is a strictly mandatory field. The system shall enforce a minimum character limit of 20 characters to ensure sufficient context is provided to the Admin team. Counter Logic: The system shall display a real-time character counter aligned to the bottom-right of the textarea, updating dynamically (e.g., "0 / 1000 characters"). Input shall be hard-blocked upon reaching 1000 characters.

FR-ACS-MDR-3.4 Mandatory Evidence (Media Dropzone): The system shall render a large rectangular upload zone with a dashed border.

UI Layout: The dropzone must contain a centered Camera/Upload icon, bold text reading "Click to upload or drag and drop", and subtext reading exactly: "1 to 10 photos required. JPG, JPEG, PNG, or HEIC, max 5MB per file."

Constraint: Requires at least 1 and up to 10 photos/receipts showing the exact damage. The system shall strictly enforce accepted file formats (.jpg, .jpeg, .png, .heic, .heif) and block any individual file payload exceeding the 5MB ceiling limit.

## FR-ACS-MDR-4 Issue Categories & Routing Logic

When the form is submitted, the backend shall route the ticket based on the selected category:

FR-ACS-MDR-4.1 Admin Review Categories (Manual Processing): Claims categorized as Vehicle Damage, Deep Cleaning / Smoking, and Vehicle Loss are considered high-severity. The system shall strictly route these directly to the Admin Review queue regardless of the requested claim amount. (Note: Standard Cleaning and Deep Cleaning are two distinct categories).

FR-ACS-MDR-4.2 Auto-Charge Categories (System Processed): Claims categorized as Tolls & Citations, Fuel Miscalculation, Late Return Fee, and Standard Cleaning shall be auto-processed by the system using the uploaded receipt/photo evidence, strictly subject to the auto-charge ceilings defined in FR-ACS-MDR-4.3.

FR-ACS-MDR-4.3 Auto-Charge Ceilings & Routing Escapement: The system shall enforce both specific and general auto-charge ceilings. Any claim exceeding these strict limits must automatically bypass the auto-charge flow and be diverted to the Admin Review queue:

Specific Category Cap (Fuel Miscalculation): Maximum $75 per claim.

General Category Cap (All other Auto-Charge Categories): Maximum $150 per line item.

Global Booking Cap: Maximum $300 total across all auto-charged claims per booking.

## FR-ACS-MDR-5 Action Buttons & Submission State

FR-ACS-MDR-5.1 Button Layout: At the bottom of the form card, the system shall render a right-aligned flex container housing two buttons: a ghost/outline "Cancel" button and a primary blue "Submit Report" button.

FR-ACS-MDR-5.2 Disabled UI State Gate: To enforce the mandatory evidence rule, the "Submit Report" button shall initialize in a visually disabled state (reduced opacity, unclickable). It shall only transition to an active, clickable state when:

A category is selected.

A valid claim amount is entered (Note: The Claim Amount is no longer a blocking factor. A report can be submitted with a $0.00 amount).

At least one valid photo/receipt has been successfully uploaded into the dropzone.

A valid incident description is entered (meeting the minimum 20-character requirement).

FR-ACS-MDR-5.3 Submission Trigger: Clicking the active "Submit Report" button shall generate a dispute ticket, initiate the financial hold protocol, and instantly transition the UI to the Success State screen.

## FR-ACS-MDR-6 Success State Screen (Post-Submission)

FR-ACS-MDR-6.1 UI Transition: Upon successful submission, the system shall completely replace the input form card with a centralized success confirmation card. While the top page header is preserved, the Time-Sensitive Alert Banner (FR-ACS-MDR-2.2) shall be completely hidden from the viewport to prevent post-submission confusion (strictly aligning with the Success State UI mockup).

FR-ACS-MDR-6.2 Success Content: The success card shall render a green checkmark icon at the top. Below the icon, the system shall display the bold title: "Report Submitted Successfully". The body text shall dynamically inject the Trip ID and read exactly: "Your claim for trip #[Trip_ID] has been received. Our Admin Operations Team will review the details and photographic evidence provided. You will receive an update via email and your notification center within 2-3 business days."

FR-ACS-MDR-6.3 Navigation Actions: The system shall render a centered flex container at the bottom of the success card housing two navigation buttons:

A primary solid blue button labeled "Return to Dashboard" (Navigates to the Host Booking Management screen).

A secondary outline button labeled "View My Reports" (Navigates to the Dispute/Ticket tracking center).

## FR-ACS-MDR-7 Financial Holds & Resolution Workflow

FR-ACS-MDR-7.1 Renter Payment Method Status: Upon the Host submitting a valid damage report, the system shall record the claim but no immediate financial hold is placed on the renter's card pending Admin review."

FR-ACS-MDR-7.2 Pending Claim Amount: The system shall process the requested claim amount strictly independent from the standard trip payout. The regular trip earnings (the clean portion) shall be released to the Host on the standard payout schedule. The requested claim amount shall remain in a pending status and will only be credited to the Host's payout balance upon successful resolution by the Admin Operations Team and the conclusion of the 72-hour renter contest window

FR-ACS-MDR-7.3 Renter 72-Hour Contest Window (Email-Based Workflow): The Renter is granted a strict 72-hour contest window to review the claim. In Phase 1 MVP, to streamline development, this resolution workflow shall be handled entirely via the Admin Operations Team's official email communication. To prevent financial discrepancies, the initialization of the 72-hour countdown timer is strictly dependent on the claim's routing category:

Auto-Charge Categories (FR-ACS-MDR-4.2): The 72-hour countdown begins immediately upon the Host's successful submission. The system automatically dispatches the claim notification email to the Renter.

Admin Review Categories (FR-ACS-MDR-4.1): The 72-hour countdown is paused upon Host submission. It begins strictly after the Admin Operations Team completes the manual review, finalizes the approved claim amount, and explicitly dispatches the official claim resolution email to the Renter.

FR-ACS-MDR-7.3.1 Accept Charge (Via Email): If the Renter agrees to the finalized damage claim, they are instructed to reply to the official Support Email explicitly confirming their acceptance. Upon receiving written confirmation, the Admin Operations Team shall manually authorize the platform to capture the requested amount from the Renter's payment method.

FR-ACS-MDR-7.3.2 Submit Counter-Evidence (Via Email): If the Renter chooses to contest the claim, they must reply directly to the official Support Email thread within the active 72-hour window. The Renter shall submit all text-based arguments and photographic counter-evidence via email attachments. The Admin Operations Team will review the media and manually adjudicate the final resolution.

FR-ACS-MDR-7.3.3 Auto-Escalation (No Response Fallback): If the strict 72-hour contest window expires without any email response from the Renter (neither accepting the charge nor submitting counter-evidence), the system shall strictly NOT auto-capture the funds. Instead, the system shall automatically escalate the ticket to the Admin Review queue (updating the ticket status to "Under Admin Review"). The Admin Operations Team will make a final manual resolution decision based solely on the Host's initial evidence.

FR-ACS-MDR-7.4 Resolution Capture:If the charge is approved by the Admin (or accepted by the Renter), the system shall directly capture the approved penalty amount from the Renter's active payment method on file. If the card fails the charge, the system shall trigger the outstanding collection workflow.

Overage Payment Failure & Collection Protocol: If the additional overage charge is unsuccessful (e.g., insufficient funds, locked card), the system shall strictly execute the following fallback process:

Notification & Retry: The system shall instantly notify the Renter via Email and In-App Push to update their payment method, and automatically retry the charge according to the platform's standard retry policy.

Manual Collection Escalation: If all automated retries fail, the system shall generate an outstanding payment request flag on the Renter's account. The case shall then be transferred to the Admin Operations Team for the manual collection process.

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Manual Damage Report | Relies entirely on Host self-reporting via photos and written descriptions. Bypasses AI damage detection (Phase 2 feature) and routes all physical damage claims directly to Admin Review regardless of the amount. | Timeout Restriction: Once the strict 24-hour post-trip window expires, the system disables financial claim submissions and closes the trip automatically. |
| Routing & Ceilings | Minor incidental claims (e.g., tolls, missing fuel) under $150 are Auto-Charged. Major claims (Damage, severe cleaning) are forced to Admin Review. | Ceiling Exceeded: Any claim exceeding the $300 total or $150 line-item limit is automatically intercepted and forced into the Admin Review queue. |
| Mandatory Evidence | Strictly mandates manual photo evidence (1 to 10 photos, accepted formats: .jpg/.jpeg/.png/.heic/.heif, max 5MB per file) and a written description to validate any claim. | Missing Evidence: The "Submit Report" button remains strictly disabled until at least one valid media asset is successfully uploaded. Size/Format Error: Triggers an inline error if a file exceeds 5MB or uses an unsupported format. |
| Financial Holds & Capture | Places the requested claim amount in a pending status for review, without freezing the Renter's card. | Payment Capture Failure: Payment Capture Failure: If the Renter's card fails the penalty charge, the system flags the account for collection. |
| 72-Hour Contest Window | Email-based workflow (MVP). Grants the Renter a 72-hour window to review, accept, or dispute via email. If there is no response, the system auto-escalates to Admin Review (strictly no auto-capture). | (N/A - Standard dispute timeline enforcement) |

# ✅ View Report

# Software Requirements Specification: View Report (Dispute Center)

The Dispute Center provides a centralized, Master-Detail tracking interface for users to monitor the status of their submitted damage reports, financial claims, and support tickets. The module is split into two primary states: "Active Disputes" (ongoing cases with financial holds) and "Closed Tickets" (resolved or denied cases with archived records).

## FR-ACS-VRP-1: Global Layout & Navigation (Master-Detail)

FR-ACS-VRP-1.1 Three-Column Layout: The screen shall utilize a responsive 3-column enterprise dashboard layout consisting of a Global Navigation Sidebar, a Master Ticket List, and a Detail Panel.

Role-Based Access Constraint (Host Exclusive): The View Report (Dispute Center) module is strictly a Host-exclusive enterprise/fleet management interface. Renters do not have access to this module, nor do they have a corresponding in-app UI for active disputes in Phase 1 (MVP). As defined in FR-ACS-MDR-7.3 (Email-Based Workflow), Renters shall receive claim notifications, review submitted evidence, and execute their 72-hour contest actions entirely via official email communication with the Admin Operations Team. Developers are not required to build any renter-facing dispute review UI for Phase 1.

FR-ACS-VRP-1.2 Global Navigation Sidebar (Leftmost):

The sidebar shall display a header titled "Dispute Center" with a sub-label (e.g., "Fleet Management" or "Enterprise Management").

It shall contain vertical navigation tabs with corresponding icons: Active Disputes (with a warning triangle icon), and Closed Tickets (with a checkmark icon).

The currently selected tab shall be highlighted with a blue active-state background and a solid blue left border.

FR-ACS-VRP-1.3 Top Navbar Actions: The global top navbar shall include a global search bar ("Search tickets, assets..."), Notification Bell, Help icon, and User Profile avatar.

## FR-ACS-VRP-2: Ticket List Panel (Master View)

The middle column renders a scrollable list of tickets based on the active navigation tab.

FR-ACS-VRP-2.1 List Header: The system shall display a header titled "My Reports & Disputes" (for Active) or "Closed Tickets" with a subtext (e.g., "Last 3 months of archived records"), alongside a filter/sort icon.

FR-ACS-VRP-2.2 Ticket Card UI: Each ticket shall be rendered as a clickable card displaying:

Ticket ID (e.g., #TKT-9921) and a dynamic Status Badge (e.g., Under Review, Awaiting Renter, Resolved, Denied).

Issue Category (e.g., Vehicle Damage, Fuel Miscalculation, Late Return Fee, Tolls & Citations).

Trip ID and Incident Date (e.g., Trip #TRP-84920 • Oct 14, 2026).

Disputed Amount formatted in USD (e.g., $250.00).

FR-ACS-VRP-2.3 Active Card State: The currently selected ticket card shall be highlighted with a blue left border and a subtle drop shadow to indicate it is being viewed in the right panel.

FR-ACS-VRP-2.4 List Pagination & Lazy Loading Constraints: To optimize performance within the Master-Detail layout, the Ticket List column shall implement a vertical infinite scroll (lazy loading) mechanism rather than traditional numeric pagination.

Initial Load Limit: Upon rendering the active tab, the system shall fetch and display an initial batch of 20 ticket records, sorted in reverse chronological order (newest first).

Scroll Trigger: As the user scrolls to the bottom boundary of the active list, the system shall asynchronously fetch and append the next batch of 20 records.

Loading State: A subtle loading spinner shall be displayed at the bottom of the list during the background data fetch.

End of List Indicator: When no further records exist in the database (or when reaching the strict "Last 3 months" limit for the Closed Tickets tab), the infinite scroll shall terminate. The system shall display a subtle text indicator at the absolute bottom of the list reading exactly: "No more tickets to display."

FR-ACS-VRP-2.5 Ticket List Filtering Constraints:

The system shall provide a multi-select filtering mechanism to allow users to refine the ticket list.

Interaction: Clicking the filter icon located in the List Header (FR-ACS-VRP-2.1) shall toggle an overlay dropdown menu containing checkbox-based filter groups.

Filter Groups: The dropdown shall dynamically render two distinct categorization groups:

Status (Dynamic Tab-based Rendering): The system shall strictly filter the available status checkbox options to match the context of the active navigation tab:

Active Disputes Tab: The dropdown shall strictly render ONLY Under Review and Awaiting Renter. (The Resolved and Denied options must be completely hidden to prevent zero-result queries).

Closed Tickets Tab: The dropdown shall strictly render ONLY Resolved and Denied. (The Under Review and Awaiting Renter options must be completely hidden).

Category (Static): Includes multi-select checkboxes for Vehicle Damage, Late Return Fee, Fuel Miscalculation, Tolls & Citations, Standard Cleaning, Deep Cleaning / Smoking Fines, and Vehicle Loss. (These options remain constant across both tabs).

Filter Controls: The bottom of the filter dropdown shall anchor two action buttons:

"Apply Filters" (Primary Button): Clicking this button shall close the dropdown, trigger an asynchronous background request to fetch the filtered ticket records, and reset the list's lazy loading sequence back to the initial batch of 20 records.

"Clear All" (Secondary/Ghost Button): Clicking this button shall instantly deselect all active checkboxes within the dropdown.

## FR-ACS-VRP-3: Ticket Detail Panel (Active Disputes)

FR-ACS-VRP-3.1 Detail Header & Actions:

The header shall display the Ticket ID (e.g., "Ticket #TKT-9921") alongside the active Status Badge (e.g., Amber "Under Review").

The top-right corner shall house two action buttons: an outline "Download PDF" button and a primary blue "Contact Admin" button.

Action - "Contact Admin" (Urgent Contact Modal): Clicking this primary blue button shall strictly NOT navigate the user away from the active dispute view. Instead, it shall trigger a centered modal overlay titled "Contact Administration".

Modal Content: The modal shall provide out-of-band communication channels for urgent inquiries related to the active ticket, displaying:

A dedicated Admin/Support Hotline phone number (formatted as a tel: link for click-to-call functionality).

A direct Support Email address (formatted as a mailto: link). The system shall dynamically inject the current Ticket ID into the email subject line (e.g., Subject: Urgent Inquiry regarding Ticket #TKT-9921).

Dismissal: An "X" icon or "Close" button shall dismiss the modal, seamlessly returning the user to their active ticket view.

Action - "Download PDF": Clicking this outline button shall trigger a client-side execution to compile the active ticket's layout (including the textual description, timeline history, and photographic evidence grid) into a flattened, downloadable PDF document.

Error Fallback: If the compilation fails or the PDF generation service is unavailable, the system shall intercept the process and display a red error toast notification reading exactly: "Unable to generate PDF. Please try again."

FR-ACS-VRP-3.2 Financial Hold Alert Banner:

The system shall render a full-width blue informational banner (blue background, blue border) with an info icon.

Banner Text: "Financial Hold Active: The disputed amount of $[Amount] is currently paused and will not be released until the final resolution is reached."

FR-ACS-VRP-3.3 Immutable Evidence Viewer: The system shall render the submitted claim details in a strictly read-only, immutable state to preserve the integrity of the dispute record.

Claim Summary Grid: Displays the Category, Disputed Amount (formatted in USD), and Incident Date.

Description Block: Directly below the summary grid, the system shall render the exact incident description text submitted by the user. This text container shall support multi-line wrapping to accommodate long paragraphs and must strictly disable any inline editing capabilities.

Photographic Evidence (Horizontal Scroll Container): The system shall render the uploaded evidence photos as uniform square thumbnails aligned strictly in a single horizontal row.

Interaction (Horizontal Scroll & Preview): To strictly preserve the vertical layout space of the detail panel, the image container shall implement a native horizontal scrollbar (overflow-x: auto / overflow-x: scroll). Users shall be able to manually scroll or swipe left and right to browse the entire evidence gallery.

(Optional Detail View): Clicking on any specific thumbnail within this horizontal scrollable row shall open the high-resolution original image in a full-screen modal overlay (lightbox) for detailed visual inspection.

FR-ACS-VRP-3.4 Active Action Footer:

At the bottom of the detail panel, the system shall provide an outline button labeled "+ Add Note for Admin" to allow ongoing communication.

## FR-ACS-VRP-4: Ticket Detail Panel (Closed Tickets)

FR-ACS-VRP-4.1 Detail Header & Actions:

The header shall display the Ticket ID (e.g., "#TKT-9102") alongside a terminal Status Badge (e.g., Green "Resolved" or Grey "Denied").

The top-right corner shall retain the "Download PDF" and "Contact Admin" buttons.

FR-ACS-VRP-4.2 Resolution Completed Banner: The system shall render a full-width alert banner below the header, dynamically adapting its styling, copy, and financial logic based on the ticket's terminal resolution state:

1. Resolved State (Approved):

UI Banner: The system shall render a green success banner with a checkmark icon. Banner Text: "Resolution Completed: The disputed amount of $[Amount] has been approved and successfully added to your payout balance."

Financial Action: The approved funds are captured from the renter's card and credited to the Host's Stripe account.

2. Denied State (Rejected):

UI Banner: The system shall render a muted red/grey alert banner with an info/cross icon. Banner Text: "Claim Denied: This dispute has been reviewed and declined by the Admin Operations Team. The requested amount of $[Amount] will not be awarded."

Denial Reason: Directly below the banner or within the Activity Timeline, the system shall display a read-only text block labeled "Reason for Denial", displaying the exact adjudication notes provided by the Admin.

Financial Action: Any standard trip payout funds that were paused for the Host (as defined in FR-ACS-MDR-7.2) shall be released and unblocked."

FR-ACS-VRP-4.3 Immutable Evidence Viewer: The system shall render the submitted claim details in a strictly read-only, immutable state to preserve the integrity of the dispute record.

Claim Summary Grid: Displays the Category, Disputed Amount (formatted in USD), and Incident Date.

Description Block: Directly below the summary grid, the system shall render the exact incident description text submitted by the user. This text container shall support multi-line wrapping to accommodate long paragraphs and must strictly disable any inline editing capabilities.

Photographic Evidence (Horizontal Scroll Container): The system shall render the uploaded evidence photos as uniform square thumbnails aligned strictly in a single horizontal row.

Interaction (Horizontal Scroll & Preview): To strictly preserve the vertical layout space of the detail panel, the image container shall implement a native horizontal scrollbar (overflow-x: auto / overflow-x: scroll). Users shall be able to manually scroll or swipe left and right to browse the entire evidence gallery.

(Optional Detail View): Clicking on any specific thumbnail within this horizontal scrollable row shall open the high-resolution original image in a full-screen modal overlay (lightbox) for detailed visual inspection.

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Navigation Tabs | Switches the Master Ticket List between "Active Disputes" (ongoing) and "Closed Tickets" (archived/resolved). | (N/A - Standard navigation) |
| Alert Banners | Active: Blue banner warning that funds are paused. Closed (Resolved): Green banner confirming funds are added to payout balance. Closed (Denied): Muted red/grey banner stating the claim was declined. | (N/A - Driven by backend ticket status) |
| Resolution Timeline | Visualizes chronological steps. Active steps highlight in amber ("CURRENT"); completed steps show a blue checkmark. | (N/A - Auto-generated by system events) |
| Action Buttons | Header provides "Download PDF" (exports record) and "Contact Admin" across all states. | PDF Generation Failure: Displays an error toast "Unable to generate PDF. Please try again." |
| State Mutability | Active Tickets: Allows adding notes via "+ Add Note for Admin". Closed Tickets: Hard-locks the interface and displays "This record is archived and cannot be modified." | (N/A - Archival rule enforcement) |

# ✅ Help Center

# Software Requirements Specification: Help Center & Legal Matters

The Help Center provides a centralized knowledge base and support ecosystem, segmented by user roles (Guest vs. Host) and legal documentation. It relies on self-service FAQ accordions, role-based topic hubs, and a dedicated legal policy viewer.

## FR-ACS-HLP-1: Help Center Main Dashboard (Discovery Interface)

This screen serves as the primary entry point for users seeking support and platform information.

FR-ACS-HLP-1.1 Global Header Entry Point: The system shall provide a persistent and globally accessible entry point to the Help Center directly from the main Global Navigation Header.

Help Icon Indicator: The top-right section of the global header (positioned strictly between the Notification Bell and the User Profile Avatar) shall render a persistent interactive Help icon (represented by a ? symbol).

Navigation Action: Clicking this Help icon shall immediately navigate the user to the Help Center Main Dashboard (Discovery Interface).

FR-ACS-HLP-1.2 Hero Search Section: The page header shall display a prominent title reading exactly: "How can we help you?" accompanied by the subtext: "Find answers to common questions about your journey." A centralized, full-width search bar shall be rendered with a magnifying glass icon and the placeholder "Search documentation...".

FR-ACS-HLP-1.1.1 Dynamic Auto-Suggest Logic: As the user types (minimum 3 characters), the system shall trigger a dynamic auto-suggest dropdown displaying matched results.

1. Search Scope & Priority: The search query shall strictly index and prioritize results across three content domains in the following order:

Priority 1: Knowledge Base Articles (Guest & Host Topics from FR-ACS-HLP-3).

Priority 2: FAQs (Dashboard Accordions from FR-ACS-HLP-1.3).

Priority 3: Legal Documents (Policies & Guidelines from FR-ACS-HLP-2).

2. Result Navigation Actions (Routing): Clicking a specific result in the auto-suggest dropdown shall trigger distinct routing behaviors based on the content type:

If an Article is clicked: The system shall navigate the user directly to the dedicated Article Detail screen (FR-ACS-HLP-3.3).

If a Legal Document is clicked: The system shall navigate the user to the Legal Center screen (FR-ACS-HLP-2) and automatically scroll the viewport to anchor directly on the relevant <h2> policy section.

If an FAQ is clicked: The system shall return the user to the Main Help Dashboard (if not already there), auto-scroll to the FAQ section, and programmatically expand the target accordion row to reveal the answer.

FR-ACS-HLP-1.3 Category Filter Pills:

Below the search bar, the system shall render a horizontal row of clickable pill-shaped filter buttons: Insurance, Booking, Earnings, Cancellations, Account.

Clicking a pill shall filter the FAQs displayed below it, highlighting the active pill in a solid blue state.

FR-ACS-HLP-1.4 Interactive FAQ Accordion:

The system shall display a vertical list of top FAQs presented as accordion cards.

Each item shall feature a left-aligned contextual icon (e.g., Shield, Calendar, Wallet) and a right-aligned down-caret icon.

Clicking an FAQ row shall expand the accordion downward to reveal the text answer.

FR-ACS-HLP-1.5 Role-Based Navigation Hubs:

At the bottom of the dashboard, the system shall render a two-column grid containing distinct navigation cards for different user personas:

Guest Hub Card: Features a User icon, a short description ("Renting a vehicle? Discover guides on booking, pick-up protocols, and trip insurance coverage."), three inline topic links (Identity Verification, Picking up your car, Billing & Refund policies), and a primary blue button "Browse Guest Topics".

Host Hub Card: Features a Car icon, a short description ("Managing a fleet? Learn about listing your cars, maximizing earnings, and maintenance requirements."), three inline topic links (Performance Analytics, Maintenance Guidelines, Payout Schedules), and a primary dark navy button "Browse Host Topics".

Action - "Browse Guest Topics": Clicking this button shall navigate the user to the dedicated Guest Knowledge Base Screen (defined in FR-ACS-HLP-3), displaying renter-specific policies and operational guides.

Action - "Browse Host Topics": Clicking this button shall navigate the user to the dedicated Host Knowledge Base Screen (defined in FR-ACS-HLP-3), displaying fleet management and earnings guides.

## FR-ACS-HLP-2: Legal Center & Policies Screen (Document Viewer)

This screen provides a structured, read-only interface for reviewing all platform agreements and rules.

FR-ACS-HLP-2.0 Global Footer Entry Point: The system shall provide persistent entry points to the Legal Center directly from the platform's Global Footer.

Footer Links: The "Legal" pillar within the global footer (as defined in FR-ACS-HOM-4.2) shall render direct text links to core legal documents (e.g., Terms of Service, Privacy Policy, Security Compliance).

Navigation Action: Clicking any of these specific legal links shall navigate the user to the Legal Center & Policies Screen (Document Viewer).

Dynamic Document Loading: Upon navigation, the system shall automatically load the clicked document's rich-text content into the main viewing area and highlight the corresponding active link within the Legal Center Sidebar (FR-ACS-HLP-2.2).

FR-ACS-HLP-2.2 Page Layout & Global Title:

The screen shall utilize a multi-column layout. The top of the main layout shall display a large, bold section title: "Legal matters".

FR-ACS-HLP-2.3 Legal Center Sidebar Menu:

The right side of the screen shall feature a persistent, light-blue tinted sidebar menu titled "Legal Center" with the subtitle "Rules & Guidelines".

The sidebar shall contain vertical navigation links with corresponding icons: Terms of service, Cancellation policy, Privacy policy, Community guidelines, Nondiscrimination policy.

The currently active document shall be highlighted with a solid blue active state background.

At the absolute bottom of the sidebar, the system shall anchor a secondary outline button labeled "Contact Support". Clicking this button shall initiate the unified MVP Support Contact Flow, opening the global "Contact Support" modal (defined in FR-ACS-HLP-4).

FR-ACS-HLP-2.4 Main Document Content Area:

The main content column (left side) shall display the active document title (e.g., "Terms of service") alongside a timestamp indicating the most recent update (e.g., "Last revised: May 5, 2026").

FR-ACS-HLP-2.5 In-Page Navigation (Table of Contents):

Directly below the document title and revision date, the system shall render an "ON THIS PAGE" index containing hyperlinked bullet points mapping to the document's sections (e.g., Introduction, Eligibility, registration, verification, Fees, taxes, Your commitments, Content).

Clicking an index link shall smoothly scroll the viewport down to the corresponding heading.

FR-ACS-HLP-2.6 Rich-Text Legal Sections:

The system shall render the legal content as structured paragraphs under bold headings (e.g., Introduction, Eligibility, Fees & taxes) to ensure high readability and compliance.

## FR-ACS-HLP-3: Role-Based Knowledge Base (Guest & Host Topics)

This module defines the dedicated dual-column layout for role-specific help documentation. The interface dynamically renders distinct components based on the active role context (Guest vs. Host).

FR-ACS-HLP-3.1 Global Layout & Header: The screen utilizes a two-column layout. The top navigation header shall display a persistent "<- Back to Help Center" text link on the top-left to return the user to the main Help dashboard.

FR-ACS-HLP-3.2 Dynamic Sidebar Menu (Left Column): The left sidebar shall render contextual navigation links based on the active role:

Guest Context:

Section Title: "GUEST TOPICS".

Menu Links: Identity Verification, Booking & Payments, Picking Up Your Car, Trip Insurance, Cancellations & Refunds.

Host Context:

Section Title: "HOST TOPICS".

Menu Links: Listing Your Vehicle, Fleet Management, Performance Analytics, Maintenance Guidelines, Payout Schedules.

Active State: The currently viewed topic in the sidebar shall be highlighted with a solid blue background.

FR-ACS-HLP-3.3 Article Content Area (Right Column): The main right column shall render the rich-text documentation containing the following structural elements:

Breadcrumb: Displays the navigation path at the top (e.g., Help Center > Guest Topics > Picking Up Your Car).

Hero Image (Optional/Dynamic): The system shall support rendering a full-width hero image banner with overlaid badges (e.g., "Essential Guide") below the breadcrumb.

Article Metadata: Displays a bold H1 Title, accompanied by a calendar icon showing the "Last updated: [Date]" and an optional clock icon showing read time (e.g., "5 min read").

Rich Text & Callouts: Renders the article paragraphs, bold bullet points, and special inline informational callout boxes (e.g., blue "Safety Tip" or "Expert Tip" containers with an info 'i' icon).

FR-ACS-HLP-3.4 Escalation & Feedback Footer: At the absolute bottom of the article content, the system shall render a unified support resolution container:

Support Block: A grey container reading "Still need help?" with a subtext (e.g., "Our support team is available 24/7...").

Guest Context Actions: Renders a primary "Contact Support" button. (FR-ACS-VRP-3.1)

Host Context Actions: Renders a single, wide primary "Contact Support" button with a chat icon.

# Summary Table

| Field | Requirement | Error / Fallback Trigger |
|---|---|---|
| Search & Discovery | Centralized search bar ("Search documentation...") with topic filter pills (Insurance, Booking, etc.) to quickly locate help articles. | No Results: Displays a "No articles found" message if the search query yields zero matches. |
| FAQ Accordion | Displays short-form answers in an expandable click-to-open row format to save screen space. | N/A - Read-only UI behavior) |
| Role-Based Hubs | Splits deep-dive content into two distinct cards: a blue Guest Hub and a navy Host Hub, complete with descriptive text and quick-links. | (N/A - Standard navigation components) |
| Legal Center Sidebar | A sticky right-aligned navigation menu allowing users to switch between different policy documents. Houses the "Contact Support" button. | (N/A - Standard navigation) |
| Document Viewer | Displays the active policy text with an "On this page" anchor link index to jump between sections. Explicitly shows the "Last revised" date. | (N/A - CMS driven content) |

# Draft

# Reply Email

Dear Ms. Lee,

We have carefully reviewed your feedback regarding ACShare and wish to provide a formal response. Please consider the following points regarding the current project status:

1. Inconsistencies in AI-Generated Guidance:

The use of OpenAI for your assistant has resulted in inconsistent responses, causing significant confusion in our development workflow. For instance:

Regarding the cancellation policy:
	+ Initial Guidance: "Use a tiered, asymmetric policy — renter-friendly far out, host-protective close-in; hosts penalized more for cancellations because they break trust. Renter cancels: >24h before trip start = full refund; 1–24h = 50% refund of base price (host keeps 50%, platform keeps service fee); <1h or no-show = 0% refund. Cleaning fees always refunded. Host cancels: any time before trip = full refund to renter + $50 inconvenience credit for rebooking + a strike on the host's record. Three host cancellations in 12 months = listing suspension"

+ Revised Guidance: "Three policy tiers (Flexible / Standard / Strict) shown on the listing card, listing page, checkout, and Trip view with a live countdown to the next refund tier. Host-side cancellations within X hours of trip start incur a penalty enforced by us, not self-reported".

Regarding price calculation:

Previous Specification: Formula at checkout: renter_total = host_price + cleaning + other_fees + (taxable_base × combined_rate) + renter_service_fee, where taxable_base typically includes the host price + cleaning but excludes the renter service fee in most states (varies — verify per state).

Current Specification: Show exact line items at checkout: daily rate × days, trip fee, service fee, taxes (per jurisdiction), young-driver fee, delivery fee, protection plan.

Such inconsistencies result in a significant expenditure of resources to redefine business rules.

2. Alignment with Project Proposal:

I would like to emphasize that our feature suggestions are strictly based on the original Proposal.

In the feedback provided, we noted several features that fall outside the scope of the MVP phase. We recommend that certain features be excluded from the initial release to maintain alignment with the project proposal. It is essential that we reach an agreement on the MVP scope to ensure project feasibility.

| Feature | Out of scope in MVP |
|---|---|
| Renter Verificaiton | Automatically renter driving license verification |
| Listing | Favorite section Limited mileage Promo code Protection plan Type of payments -> Only pay now |
| Trip/Booking | Change pick up location Vehicle Delivery Extend trip Review host Review renter |
| Host | Host Earning Plan Instant booking |
| System | In-web message between host and renter |

3. Please also confirm for us about those business rules below

| Flow/Rules | Our Suggestion |
|---|---|
| A Booking / Trip | Stage 1 — Booking Initiation The booking journey begins when a renter finds a vehicle they are interested in on the ACShare marketplace. Step 1 — Vehicle Selection The renter browses the ACShare marketplace and selects a vehicle. On the listing page, the renter enters their desired pick-up location, start date, and end date, then clicks the "Continue" button to proceed to the checkout page. Step 2 — Checkout Form The renter is directed to the checkout page where they are required to complete two sections: Personal Information: The renter provides their full name, phone number, and email address. Payment Information: The renter enters their payment details including card number, expiration date, security code, and billing country. On the right side of the page, a trip summary card displays the vehicle name, pick-up location, start and end dates, price per day, and total price so the renter has full visibility of their booking before confirming. Step 3 — Booking Submission Once all required fields are completed, the renter clicks the "Book Trip" button. The system processes the payment information and submits the booking request to the host for confirmation. Step 4 — Booking Confirmation The renter is directed to a booking confirmation screen. A confirmation message notifies the renter that their booking request has been successfully sent to the host. The renter is encouraged to complete their account verification at this stage to ensure a smooth check-in experience. Stage 2 — Trip Lifecycle Once the booking is submitted, the trip moves through five distinct phases. The renter can track the current phase at any time through the Trip Management page, which displays a real-time status bar showing the progress of the booking. Phase 1 — Pending Awaiting host confirmation After the booking is submitted, the trip enters the Pending phase. During this phase, the host reviews the booking request, request the renter verification and decides whether to accept or decline. The renter will be notified once the host responds. No action is required from the renter at this stage. The renter may cancel the request during this phase if needed. Phase 2 — Check-in Vehicle condition documentation Once the host confirms the booking, the trip moves to the Check-in phase on the agreed start date. At this stage, the renter is required to document the current condition of the vehicle by uploading photos before taking possession of the car. This protects both the renter and the host by establishing a clear visual record of the vehicle's condition at the start of the trip. Phase 3 — Ongoing Active trip After check-in is completed, the trip transitions to the Ongoing phase. The renter is now in possession of the vehicle and the trip is actively in progress. During this phase, the renter has access to an Emergency button within the trip detail page. This feature allows the renter to immediately request urgent assistance in the event of an accident, breakdown, or safety concern during the trip. Phase 4 — Check-out Vehicle return and condition documentation When the trip reaches its end date, the trip moves to the Check-out phase. The renter is required to upload photos of the vehicle's condition at the time of return, mirroring the check-in documentation process. This creates a complete before-and-after record of the vehicle condition for both parties. Once the photos are submitted, the vehicle is considered returned and the trip is closed. This phase is for the dispute resolution Phase 5 — Finished Trip completed After a successful check-out, the trip moves to the Finished phase. The renter can view the full trip summary including vehicle details, dates, pick-up location, and payment information from the Trip Management page at any time. Cancelled Booking cancelled A booking may enter the Cancelled state if the renter chooses to cancel the request during the Pending phase. When a cancellation occurs, the renter can track the status of their refund directly from the Trip Management page. |
| Renter Verification | When Verification is Triggered Verification is first introduced to the renter immediately after they complete the checkout form and receive their booking confirmation. At this stage, the renter is presented with a prominent "Complete Verification" call-to-action on the confirmation screen. This is intentionally designed as the primary next step to encourage early completion, while a de-emphasized "Back to Home" option is available for renters who choose to defer. Renters who do not complete verification at this stage may return to it at any time through their Account Management page. Additionally, a persistent verification alert banner is displayed on the renter's Trip Management page for as long as their verification remains incomplete, serving as a continuous reminder. Verification Steps The verification process consists of three sequential steps presented as a guided flow. Step 1 — Phone Number Verification The renter begins by creating an account using their phone number. The renter enters their phone number and password, then clicks "Send OTP". A six-digit one-time password is sent to the provided phone number. The renter enters the six-digit code into the verification screen to confirm ownership of the phone number. Upon successful entry, phone verification is marked as complete and the renter proceeds to the next step. Step 2 — Email Verification The renter is presented with their email address as provided during checkout. The renter has two options: Verify Email — The system sends a six-digit security code to the email address on file. The renter enters the code on the verification screen to confirm ownership of the email address. Upon successful entry, email verification is marked as complete. Change Email — If the renter wishes to use a different email address, they may update it before proceeding with verification. Step 3 — Driving License Upload The renter is required to submit three photos to complete driving license verification: Front of Driver License — A clear, close-up photo showing all four corners of the license. Back of Driver License — A clear photo of the reverse side showing all information and barcodes. Selfie with License — A photo of the renter holding their license next to their face, with their head, shoulders, and full arm visible. Hats and sunglasses are not permitted. The platform provides clear photo guidance to the renter before uploading, including tips on avoiding glare, flash, filters, and ensuring all text is in focus. Once submitted, the renter is informed that license verification is under manual review and that the process typically takes less than 24 hours. The renter will be notified by email once the review is complete. Host-Initiated Verification Request While verification is not a hard requirement for booking approval, hosts have the ability to review a renter's verification status before making their decision. The renter's uploaded driving license photos are visible to the host within the Renter Information section of the Booking Management page. If a renter has not yet completed their driving license verification at the time the host reviews the booking, the host may send a reminder to the renter requesting that they complete verification. However, the host retains full discretion to approve or decline the booking regardless of the renter's verification status. Verification is treated as a trust signal rather than a strict gate in Phase 1. |
| Dispute resolution | When Disputes Occur Disputes may arise at the Check-out phase when either the renter or the host identifies a problem with the vehicle condition, a late return, or a vehicle loss. At this stage, both parties are encouraged to communicate and attempt to resolve the matter between themselves before formally reporting to ACShare. Renter Responsibilities If a renter identifies any issue at the point of vehicle return, they are required to: Report the issue promptly to both the host and to ACShare as soon as the problem is identified. Early reporting is critical to ensuring the issue is properly documented and reviewed. The renter's check-out photos, submitted at the end of the trip, serve as the primary evidence of the vehicle's condition at the time of return and form the basis of any dispute review. Host Responsibilities The host is responsible for inspecting the vehicle upon return and raising any disputes within the defined reporting window. There are three categories of disputes a host may raise: Dispute Type 1 — Vehicle Damage If the host identifies damage to the vehicle upon return, the following process applies: The host has 24 hours from the time of vehicle return to formally report the damage to ACShare through the platform. Each damage report submitted by the host incurs a reporting charge, Upon submission of the damage report, the renter's deposit is placed on hold and remains frozen until the dispute is fully resolved by the ACShare operations team. The ACShare operations team will review the dispute, including the check-in and check-out photos submitted by both parties, and communicate the resolution outcome to both the renter and the host via email. Dispute Type 2 — Vehicle Loss In the event that a vehicle is reported as lost or stolen, the following process applies: The host must report the vehicle loss to ACShare immediately through the platform. Due to the severity of this category, vehicle loss disputes involve the relevant authorities. ACShare will cooperate fully with law enforcement as required. The renter's deposit is placed on hold pending the outcome of the investigation. Resolution of vehicle loss disputes is subject to the findings of the relevant authorities in addition to the ACShare operations team review. Dispute Type 3 — Late Return If the renter fails to return the vehicle by the agreed end date and time, the following charges apply automatically: A fixed inconvenience fee of 100$ charged to the renter. An additional time-based charge is applied corresponding to the number of days or hours the vehicle is returned late, calculated at the agreed daily or hourly rate. If the late return extends beyond a reasonable period without communication from the renter, the situation is escalated and treated as a potential Vehicle Loss case, at which point the authority involvement process described above is initiated. Platform Escalation All disputes that cannot be resolved directly between the renter and host are escalated to the ACShare Operations Team. The operations team manages dispute resolution via email communication with both parties. The operations team has the authority to review all submitted evidence including check-in photos, check-out photos, driving license records, and booking details before issuing a final resolution decision. |
| Cancellation policy (follow client guidance) | Renter cancels: >24h before trip start = full refund; 1–24h = 50% refund of base price (host keeps 50%, platform keeps service fee); <1h or no-show = 0% refund. Host cancels: any time before trip = full refund to renter + $50 inconvenience credit for rebooking + a strike on the host's record. Host no-show = Host cancel Three host cancellations in 12 months = listing suspension |

Identity Verification for host

Price Calculation

Payment Flow

Deposit

# Questions

Need to research

Does the system verify host or only verify listing? When

Yes,

Host: Verify when register to become a host

Renter: Only need to verify (Driving license) in the check out form (Include email + phone number)

Admin only manually verify whether the driving license valid or not.

What information does it has in a listing? What is the system process to verify a listing?

| Step | Category | Data Required |
|---|---|---|
| 1 | Identification | VIN Plate License |
| 2 | Documents | Vehicle Registration Insurance Policy |
| 3 | Details | Make, Model, Year Category Color Transmission (Auto/Manual) Seats Fuel type (Gas/Electric/Hybrid) Fuel efficiency (Good 25+ MPG, Excellent 35+ MPG) Features |
| 4 | Photos | Exterior (Front, Back, Sides) Interior Main display image |
| 5 | Condition & Mileage | Current Odometer (km) Fuel Level |
| 6 | Description | Title Description Guidelines & Rules |
| 7 | Pricing = Host receive + platform fee + Tax | Daily rate Distance Limit (km allowed per day) Overage Fee (Price per extra km) Weekly discount Monthly discount |
| 8 | Extras (*) | Prepaid refuel Unlimited mileage Prepaid EV recharge Booster seat Child safety seat … (CMS config) |
|  | Charge (Rules) (Dispute Resolution) | No smoking Tidy Fuel (Addition) CMS |
| 9 | Location & Delivery | Pickup address Delivery option Delivery Fees |
| 10 | Availability | Calendar Min 1 day Max 30 days advance |

-> How to verify the Host? (what are documents, processes, automatically?)

Manually

-> How to verify the Renter?

Manually

-> What is the Rental Workflow? Booking Stages? Reservation?

Figma

-> How to make sure to prevent system handles conflicts, buffer times, and real-time updates for the trips

No extend.

-> What is the check-in process?

Photos

Fuel Level

-> What is the check-out process?

Fuel Level

Host up post trip (Only dispute)

-> What is the process of damage reporting?

Figma

Rules of time for damage reporting

Photos

Text

-> What are pricing calculations? Platform fee? Host Earning?

| ID | Item | Calculation | Description |
|---|---|---|---|
| 1 | Trip Price | Daily Rate * Days | The base cost to rent the vehicle. |
| 2 | Discounts | - (Trip Price * %) | Automatic reductions (e.g., 10% off for 3+ day trips). |
| 3 | Trip Fee | Trip Price * 20% | Platform Fee (Renter): Charged by ACShare to run the platform. |
| 4 | Delivery Fee | Fixed Fee | Optional fee if the host delivers the car to the renter. |
| 5 | Extras | Sum of all extras | Total of all add-ons (Child seats, Prepaid refuel, etc.). |
| 6 | Sales Tax | Varies by City/State | Required by law. |
|  | Trip Total (A) | (1) + (2) + (3) + (4) + (5) + (6) | The non-refundable cost of the booking. |
|  | Instant  (B) | Fixed Amount | Refundable Escrow: Held by the platform during the trip. |
|  | Total Checkout | (A) + (B) | Total amount the renter must pay to confirm the booking. |

-> What are the payment methods? Does the platform require a deposit from the renter?

(Khách trả lời)

-> What happens when booking cancellation?

| Timing of Cancellation | Renter Refund | Host Payout |
|---|---|---|
| Free Cancellation Period (> 24 hours after booking) | 100% Refund of Trip Price, Fees, and Deposit. | 0 |
| Late Cancellation (< 24 hours before trip start) | Partial Refund: Total Trip Price minus 1-day rental fee 100% refund of Deposit | 1-Day Earnings: Host receives their 80% share of 1 day's rental. |
| Renter No-Show (Renter fails to arrive within 30 mins of start) | Penalty Applied: For trips <= 2 days: Charged the Full Trip Price For trips > 2 days: The penalty is capped at 2 days (Average Daily Rate * 2) Full refund of Deposit & Extras | Host receives 80% of the penalty. |
| Host No-Show (Host fails to arrive within 30 mins of start) | 100% Refund of Trip Price, Fees, and Deposit. | $150 Fine |

-> Is there any legal requirement for Rental Agreements and Rental Process in the USA?

-> What happens when a dispute happens (Refunds, Additional charges,...)

Thịnh: 5,7,8,9,1,3,4,14

Hân: 2,10,11 12,13

Deliverable:

Propose clearly about Process, Business Rules, Edge case based on research or benchmarking

Note out clearly all the assumptions

Deadline: 11h 7/5/2025

Components: Flowchart, Functional Requirement, Wireframe

Deliverable:

+ Đặc tả để dev hiểu

+ Format:

FR1.1

FR1.1.1

FR1.1.1.1

+ English nha

# Links

Canva

Figma: ACShare Rental Marketplace - Core Process Flow – FigJam

Proposal: Delivery - Kyanon Digital - RideArc Development Proposal - Google Docs

Master File: RideArc | Project Management (Internal) - Google Sheets

Question Deliver: RideArc | Question Tracker | Delivery - Google Sheets

Figma: Chung

RideArc_Prototype – Figma
