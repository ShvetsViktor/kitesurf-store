# KiteSurf Store — Kitesurfing Equipment E-commerce Website

![KiteSurf Store responsive website mockup](assets/readme/images/responsive-mockup.webp)

**Project Status:** Completed — ready for assessment submission

**Live Website:** https://kitesurf-store-0b61f643c595.herokuapp.com/

## Overview

KiteSurf Store is a full-stack Django e-commerce application for customers in the United Kingdom. Customers can browse, search and filter kitesurfing equipment, view product details, manage a shopping bag and complete simulated purchases as guests or registered customers.

Registered customers can manage their profiles, reuse saved delivery addresses during checkout, view their order history and delete their accounts.

**Customer-facing CRUD:** Registered customers can create, read, update and delete saved delivery addresses through **My Account → Saved Addresses**, without accessing Django Admin. Authentication, address ownership checks and form validation protect these operations. See [US12](#us12--add-delivery-address-through-account), [US13](#us13--view-and-edit-own-delivery-addresses) and [US14](#us14--delete-own-saved-delivery-address) and [TESTING.md](TESTING.md) for evidence.

Stripe Test Mode supports simulated payments, with verified payment webhooks, transactional stock management and order confirmation emails. Product catalogue and order administration are managed through Django Admin.

The application is an educational demonstration developed for the **Gateway Qualifications Level 5 Diploma in Web Application Development — Unit 4: Full Stack Frameworks with Django (F/650/3528)**. No real payments are processed or physical orders fulfilled. This is communicated in the footer, checkout page and order confirmation email.

---

## Table of Contents

- [Project Goals](#project-goals)
- [Target Audience](#target-audience)
- [User Stories and Prioritisation](#user-stories-and-prioritisation)
- [Five Planes of UX](#five-planes-of-ux)
- [Database Design](#database-design)
- [Development Process](#development-process)
- [Features](#features)
- [Testing](#testing)
- [Bugs](#bugs)
- [Technologies Used](#technologies-used)
- [Security and Data Protection](#security-and-data-protection)
- [Performance and Asset Optimisation](#performance-and-asset-optimisation)
- [Deployment](#deployment)
- [Known Limitations and Future Enhancements](#known-limitations-and-future-enhancements)
- [Credits and Acknowledgements](#credits-and-acknowledgements)
- [Repository Structure](#repository-structure)

## Project Goals

### Project Purpose

Provide an accessible, responsive online store that helps customers find suitable kitesurfing equipment and complete simulated purchases.

### User Goals

- Browse kitesurfing equipment online.
- Find products through clear navigation and product categories.
- Search and filter products.
- Access detailed product information.
- Check product availability.
- Add products to a shopping cart.
- Manage shopping cart contents.
- Complete simulated purchases securely as a guest or registered customer.
- Receive clear feedback about payments and orders.
- Register, verify an email address and recover account access.
- Manage personal account information.
- View previous orders.
- Use the website on mobile, tablet and desktop devices.

### Site Owner Goals

- Present kitesurfing equipment through a professional online storefront.
- Organise products into relevant categories.
- Maintain accurate product information and prices.
- Manage catalogue data through Django Admin.
- Remove discontinued products from the active catalogue.
- Preserve historical order information.
- Keep reliable records of customer orders.
- Provide customers with a straightforward purchasing experience.

### Project Objectives

- Design an intuitive and responsive user interface.
- Develop an original full-stack application using Django.
- Design a relational database to support the store's functionality.
- Implement appropriate user authentication and access controls.
- Provide validated customer-facing CRUD for saved delivery addresses.
- Allow customers to view and update their profiles and delete their accounts securely.
- Integrate simulated online payment processing using Stripe Test Mode.
- Support guest checkout and registered customer checkout.
- Provide email verification, password recovery and order confirmation emails.
- Apply testing throughout development.
- Deploy the completed application to a cloud hosting platform.

---

## Target Audience

KiteSurf Store is aimed at people in the United Kingdom who are interested in purchasing kitesurfing equipment online.

The website is designed with three main customer groups in mind.

### Beginner Kitesurfers

People who are new to kitesurfing and may need additional information before purchasing equipment.

Their main needs include:

- Clear product descriptions.
- Easy navigation between equipment categories.
- Visible prices and product availability.
- A straightforward purchasing process.

### Experienced Kitesurfers

Customers who already understand their equipment requirements and want to find suitable products efficiently.

Their main needs include:

- Quick access to specific equipment.
- Product search and filtering.
- Detailed product specifications.
- An efficient checkout process.

### Returning Customers

Customers who have previously purchased equipment and may want to shop again.

Their main needs include:

- Convenient access to their accounts.
- Easy management of personal information and saved delivery addresses.
- Access to previous orders.
- A consistent shopping experience.

### Business Users

Authorised store staff maintain the demonstration catalogue using Django Admin. Their needs include accurate product listings, pricing and stock information. A separate staff management dashboard is outside the initial project scope.

### User Needs and Design Response

| User need | Design response |
| --- | --- |
| Find suitable equipment | Category navigation, search and product details |
| Understand cost and availability | Visible prices, stock information and shopping bag totals |
| Purchase without unnecessary registration | Guest checkout alongside registered checkout |
| Understand payment outcomes | Payment status feedback and confirmation emails |
| Manage personal information securely | Authenticated profile, address management and private order history |
| Shop across devices | Responsive layouts and accessible controls; final verification is recorded in TESTING.md |

---

## User Stories and Prioritisation

User stories define the functional requirements of KiteSurf Store from the perspective of visitors and registered customers.

The requirements are prioritised using the MoSCoW method:

- **Must Have:** Essential functionality required for the application.
- **Should Have:** Important improvements that support the user experience.
- **Could Have:** Optional features that may be implemented if time allows.
- **Won't Have:** Features excluded from the current project scope.

### MoSCoW Status Summary

| Priority | Original stories | Status |
| --- | ---: | --- |
| Must Have | 27 | 27 completed |
| Could Have | 3 | US22, US23, US29 deferred |
| Should Have | 0 | Three later enhancements completed |

### Must Have

The 27 mandatory user stories below reproduce the current wording of their linked GitHub issues. Screenshots illustrate the deployed interface; behavioural, ownership and payment verification is recorded in [TESTING.md](TESTING.md). Acceptance criteria, development tasks and issue history are maintained in GitHub rather than duplicated here.

#### US01 — Browse products
As a visitor, I want to browse the active catalogue so that I can explore equipment.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/1) · Implemented


![Product catalogue](assets/readme/user-stories/us01-product-catalogue.webp)

#### US02 — View product details
As a visitor, I want to see product specifications so that I can decide what to buy.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/2) · Implemented


![Product details](assets/readme/user-stories/us02-product-details.webp)

#### US03 — Add products to cart
As a guest or signed-in customer, I want to add products to my cart so that I can buy several items together.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/3) · Implemented


![Add to bag](assets/readme/user-stories/us03-add-to-bag.webp)

#### US04 — Update and remove cart items
As a customer, I want to update quantities and remove products from my shopping bag so that I can manage my purchases.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/4) · Implemented


![Manage bag](assets/readme/user-stories/us04-manage-bag.webp)

#### US05 — View accurate cart totals
As a customer, I want to see item and order totals so that I know the amount due.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/5) · Implemented


See [shopping bag totals](assets/readme/user-stories/us04-manage-bag.webp).

#### US06 — Pay securely with Stripe
As a guest or registered customer, I want to pay for an order using Stripe so that I can complete a simulated purchase.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/6) · Implemented


![Stripe checkout](assets/readme/user-stories/us06-stripe-checkout.webp)

#### US07 — Payment result and webhook confirmation
As a customer, I want to see accurate payment status so that I know whether my purchase succeeded.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/7) · Implemented


![Payment cancelled](assets/readme/user-stories/us07-payment-cancelled.webp)

![Payment success](assets/readme/user-stories/us07-payment-success.webp)

Declined card feedback is displayed by Stripe Checkout; existing payment test evidence is recorded in TESTING.md. Cancellation and decline are distinct outcomes.

#### US08 — Register customer account
As a visitor, I want to create an account with email and password so that I can access account features.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/8) · Implemented


![Registration](assets/readme/user-stories/us08-registration.webp)

#### US09 — Log in and log out
As a registered customer, I want to authenticate and end my session so that I can protect my account.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/9) · Implemented


![Login](assets/readme/user-stories/us09-login.webp)

![Logout](assets/readme/user-stories/us09-logout.webp)

#### US10 — View and update own customer profile
As a registered customer, I want to view and edit my profile so that my contact information remains accurate.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/10) · Implemented


![Customer profile](assets/readme/user-stories/us10-customer-profile.webp)

#### US11 — View own order history
As a registered customer, I want to review previous paid orders so that I can track purchases.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/11) · Implemented


![Order details](assets/readme/user-stories/us11-order-details.webp)

![Order history](assets/readme/user-stories/us11-order-history.webp)

#### US12 — Add delivery address through account
As a registered customer, I want to add my own delivery address so that I can reuse it during checkout.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/12) · Implemented


![Add address](assets/readme/user-stories/us12-add-address.webp)

#### US13 — View and edit own delivery addresses
As a registered customer, I want to view and update my saved delivery addresses so that they stay accurate.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/13) · Implemented


![Edit address](assets/readme/user-stories/us13-edit-address.webp)

![Saved addresses](assets/readme/user-stories/us13-saved-addresses.webp)

#### US14 — Delete own saved delivery address
As a registered customer, I want to delete an address I no longer use so that my saved details stay relevant.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/14) · Implemented


![Delete address](assets/readme/user-stories/us14-delete-address.webp)

#### US15 — Delete own account safely
As a registered customer, I want to delete my account so that I can stop using the service.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/15) · Implemented


![Delete account](assets/readme/user-stories/us15-delete-account.webp)

#### US16 — Show validation feedback
As a user, I want to receive useful form errors so that I can correct mistakes.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/16) · Implemented


![Validation feedback](assets/readme/user-stories/us16-validation-feedback.webp)

#### US17 — Responsive accessible website
As a user, I want to shop on mobile, tablet and desktop so that I can use any device.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/17) · Completed


<img src="assets/readme/user-stories/us17-mobile-bag.webp" alt="Mobile bag" width="240">
<img src="assets/readme/user-stories/us17-mobile-catalogue.webp" alt="Mobile catalogue" width="240">
<img src="assets/readme/user-stories/us17-mobile-checkout.webp" alt="Mobile checkout" width="240">
<img src="assets/readme/user-stories/us17-mobile-homepage.webp" alt="Mobile homepage" width="240">
<img src="assets/readme/user-stories/us17-mobile-product-details.webp" alt="Mobile product details" width="240">
<img src="assets/readme/user-stories/us17-mobile-profile.webp" alt="Mobile profile" width="240">

#### US18 — Search products
As a visitor, I want to search product names so that I can find equipment quickly.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/18) · Implemented


![Product search](assets/readme/user-stories/us18-product-search.webp)

#### US19 — Filter products by category
As a visitor, I want to narrow catalogue by category so that I see relevant equipment.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/19) · Implemented


![Category filter](assets/readme/user-stories/us19-category-filter.webp)

#### US20 — Show and enforce availability
As a customer, I want to see available stock so that I cannot order unavailable quantities.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/20) · Implemented


![Product availability](assets/readme/user-stories/us20-product-availability.webp)

#### US21 — Persist session cart
As a customer, I want to keep my basket while browsing so that I do not lose selections.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/21) · Implemented


See the [shopping bag](assets/readme/user-stories/us04-manage-bag.webp) and session persistence tests.

#### US24 — Anonymous-only auth pages
As a visitor, I want to see signup/login only when logged out so that account flows are clear.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/22) · Implemented


See the [customer profile](assets/readme/user-stories/us10-customer-profile.webp) and authentication tests.

#### US25 — Protect customer data
As a customer, I want to keep my profile and orders private so that other customers cannot see them.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/23) · Implemented


Ownership and access restrictions are evidenced by the automated tests, not by screenshots.

#### US26 — Guest and registered checkout
As a customer, I want to check out with or without an account so that I can buy in my preferred way.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/30) · Implemented


![Guest checkout](assets/readme/user-stories/us26-guest-checkout.webp)

![Registered checkout](assets/readme/user-stories/us26-registered-checkout.webp)

#### US27 — Verify registration email
As a newly registered customer, I want to confirm my email so that my account email is trusted.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/31) · Implemented


![Email verification](assets/readme/user-stories/us27-email-verification.webp)

#### US28 — Reset forgotten password
As a registered customer, I want to reset my password by email so that I can recover access.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/32) · Implemented


![Password reset email](assets/readme/user-stories/us28-password-reset-email.webp)

![Password reset](assets/readme/user-stories/us28-password-reset.webp)

#### US30 — Receive paid order email
As a customer, I want to receive an order confirmation email so that I have a purchase record.

[Original issue and acceptance criteria](https://github.com/ShvetsViktor/kitesurf-store/issues/34) · Implemented


![Order confirmation email](assets/readme/user-stories/us30-order-confirmation-email.webp)

### Should Have

The initial development plan focused on essential requirements. The following enhancements were completed during final refinement.

| ID | User Story | Status |
| --- | --- | --- |
| [ENH01 — Interactive Product Image Gallery](https://github.com/ShvetsViktor/kitesurf-store/issues/53) | As a customer, I want to select and enlarge different product images so that I can examine the product from multiple perspectives before making a purchase decision. | Completed — 3 December 2026 |
| [ENH02 — Homepage Category Navigation](https://github.com/ShvetsViktor/kitesurf-store/issues/54) | As a visitor, I want to browse product categories directly from the homepage so that I can find relevant kitesurfing equipment more quickly. | Completed — 3 December 2026 |
| [ENH03 — Responsive Product Catalogue Card Refinement](https://github.com/ShvetsViktor/kitesurf-store/issues/55) | As a customer, I want to browse consistently presented and responsive product cards so that I can easily compare products across different devices. | Completed — 3 December 2026 |

ENH01 extends US02, while ENH02 enhances US01 and US19. ENH03 refines US01, US02 and US17 without changing the original Must Have requirements.

### Could Have

The following originally optional user stories were deferred to the product backlog by project decision on 1 December 2026 to prioritise the Must Have requirements.

They are excluded from the current project submission scope but remain open in the GitHub product backlog as potential future enhancements. Their original acceptance criteria are retained for future development and planning traceability.

| ID | User Story |
|---|---|
| [US22 — Sort products by price](https://github.com/ShvetsViktor/kitesurf-store/issues/24) | As a visitor, I want to sort catalogue by price so that I can compare budgets. |
| [US23 — See related products](https://github.com/ShvetsViktor/kitesurf-store/issues/25) | As a customer, I want to see relevant alternative items so that I can discover equipment. |
| [US29 — Sign in with Google](https://github.com/ShvetsViktor/kitesurf-store/issues/33) | As a visitor, I want to authenticate using Google so that I can sign in conveniently. |

### Won't Have

The following features are excluded from the initial project scope:

- Product reviews and ratings.
- Customer wishlists.
- Discount codes and loyalty programmes.
- Multiple currencies.
- Advanced inventory management.
- Dedicated staff dashboard and customer-facing product administration.
- Shipping carrier API integrations.

These features may be considered for future development.

### Development Tracking

The [GitHub issue tracker](https://github.com/ShvetsViktor/kitesurf-store/issues) records acceptance criteria, implementation, testing and closure. Development followed TDD where practical. FEAT01–FEAT04 delivered the bag, accounts, checkout and order history. ENH01–ENH03 refined the gallery, homepage and catalogue. FINAL01 #52 and FINAL02 document completed final verification. US17 and BUG04 #63 are completed; three optional stories remain deferred.

## Five Planes of UX

The UX planning for KiteSurf Store follows Jesse James Garrett's Five Planes of User Experience framework.

### 1. Strategy

The purpose of KiteSurf Store is to provide an online shopping experience for customers interested in kitesurfing equipment in the United Kingdom.

The website aims to help customers find suitable equipment, understand product specifications and complete simulated purchases through a straightforward shopping process.

The main business objective is to provide an online storefront with customer-managed account details and reliable order records. Catalogue maintenance uses Django Admin.

The target audience and their needs are described in the [Target Audience](#target-audience) section.

### 2. Scope

The implemented functionality is based on the requirements defined in the [User Stories and Prioritisation](#user-stories-and-prioritisation) section.

The essential functional requirements include:

- Product catalogue and individual product pages.
- Product search and category filtering.
- Product availability information and stock quantity validation.
- Session-based shopping cart management.
- Customer registration and authentication.
- Email verification and password recovery.
- Customer profile management.
- Guest and registered customer checkout.
- Secure simulated online payments using Stripe Test Mode.
- Payment confirmation and error feedback.
- Order confirmation emails.
- Customer order history.
- Customer-facing create, read, update and delete operations for saved delivery addresses.
- Secure customer profile updates and account deletion.
- Preservation of historical order information.

The order of features listed above reflects the customer shopping experience rather than development priority.

Implementation priorities are defined in the User Stories and Prioritisation section.

Price sorting (US22), related products (US23) and Google sign-in (US29) are excluded from the final development scope.

### 3. Structure

The Structure plane defines the information architecture, navigation hierarchy and main customer journeys of KiteSurf Store.

#### Sitemap

The sitemap shows the customer-facing pages and separates public navigation from authenticated account functionality. Django Admin is a separate staff-only interface.

```text
KiteSurf Store
│
├── Home (/)
├── Products (/products/)
│   ├── Search and Category Filtering
│   └── Product Details
├── Shopping Bag (/bag/)
├── Checkout (/checkout/)
│   ├── Contact and Delivery Details
│   ├── Order Summary
│   ├── Stripe Payment (Test Mode)
│   └── Order Confirmation
├── Accounts (/accounts/)
│   ├── Register
│   ├── Login / Logout
│   ├── Email Verification
│   └── Password Reset
└── My Profile (/profile/) [Authenticated]
    ├── Edit Profile
    ├── Saved Delivery Addresses
    │   ├── Add Address
    │   ├── Edit Address
    │   └── Delete Address
    ├── Order History
    │   └── Order Details
    └── Delete Account

Django Admin (/admin/) [Staff Only]
├── Manage Products
├── Manage Categories
└── Manage Orders
```

Search and filtering are catalogue functions, not standalone pages. Guest checkout does not require an account. The diagram represents the implemented navigation structure; nested labels describe functionality rather than exact URL paths.

#### Primary Customer Journey

1. Visit the homepage and browse, search or filter products.
2. Open a product detail page and review availability and specifications.
3. Add products to the shopping bag and adjust quantities.
4. Proceed to checkout as a guest or registered customer.
5. Enter or confirm contact and UK delivery details.
6. Complete a simulated payment through Stripe Test Mode.
7. Receive clear payment feedback and, after successful payment, an order confirmation email.

#### Registered Customer Journey

Registered customers can register, verify their email, log in, recover a forgotten password, update their profile, manage saved delivery addresses, view their own order history and delete their account. Google sign-in (US29) is outside the final scope.

#### Access and Data Protection

Customer profile, address and order-history pages require authentication and ownership checks. Historical order information is preserved independently of saved-address changes or account deletion, subject to the documented personal-data retention policy.

#### Purchase and Payment User Flow Diagram

```mermaid
flowchart TD
    A[Browse catalogue] --> B[View product and add to bag]
    B --> C[Review bag and totals]
    C --> D[Guest or registered checkout]
    D --> E{Server validation passes?}
    E -->|No| F[Show validation feedback]
    F --> D
    E -->|Yes| G[Create or reuse pending order and Stripe session]
    G --> H[Stripe Test Mode checkout]
    H -->|Declined| I[Stripe displays payment error]
    I --> H
    H -->|Cancelled| J[Retain bag and restore checkout details]
    J --> D
    H -->|Paid| K[Verify signed webhook and payment details]
    K --> L{Stock sufficient?}
    L -->|No| M[STOCK_ISSUE: administrative review]
    L -->|Yes| N[Deduct stock atomically and mark PAID]
    N --> O[Send confirmation email after commit]
    N --> P[Display confirmed order and clear matching bag]
    H -->|Browser return| Q[Check local order status]
    Q -->|Pending| R[Pending feedback and bounded refresh]
    Q -->|PAID| P
```

The browser return does not authorise payment or stock deduction; verified webhook processing determines the order state.

### 4. Skeleton

The Skeleton plane establishes the arrangement of navigation, product content, shopping controls and forms before implementation.

#### Global Layout

- **Desktop:** A visible brand identity, primary navigation, account access and shopping bag access.
- **Mobile:** A compact navigation layout with accessible controls and shopping bag access.
- **Across devices:** Consistent headings, clearly labelled form fields, visible validation feedback and responsive product cards.

#### Page Wireframes

Low-fidelity wireframes were created during PLAN02 to explore the main page layouts and user journeys. They are design references, not evidence that the features have already been implemented.

**Home page wireframe**

![KiteSurf Store home page wireframe](assets/readme/wireframes/home.webp)

**Store pages wireframes**

![KiteSurf Store catalogue, product, cart, checkout, confirmation and account wireframes](assets/readme/wireframes/store-pages-wireframes.webp)

The store-page wireframes illustrate the intended layout for product discovery, product details, shopping bag, checkout, order confirmation and customer account management. The final interface incorporates the layout refinements described below.

#### Key Interaction Decisions

- Product cards provide clear paths to product details.
- Product pages show prices, availability and an add-to-bag action.
- The shopping bag shows quantities, item totals and the overall total.
- Checkout collects necessary contact and delivery details and displays an order summary.
- Payment outcomes provide clear success or failure feedback.
- Account pages separate personal details, saved addresses and order history.

#### Customer Account — Wireframe Review

The original wireframes proposed a separate account dashboard with sidebar navigation on desktop and a navigation list on mobile.

The final implementation uses a unified, responsive My Profile page, providing direct access to personal details, delivery addresses, order history and account deletion.

This design reduces unnecessary navigation steps while retaining the required account management functionality.

The layout was visually reviewed on desktop, tablet (768px) and mobile (440px).

**Result:** PASS — No further layout changes required.

#### Header and Footer — Final Layout Review

The shared header and footer were visually reviewed on desktop, tablet (768px) and mobile (440px).

The final implementation provides:

- Consistent branding across screen sizes.
- Responsive navigation with a collapsible mobile menu.
- A visible shopping bag icon and item count across screen sizes.
- A consistent footer containing copyright information and a demonstration store disclaimer.

**Result:** PASS — No further layout changes required.

#### Final Wireframe Review Summary

| Page or Component | Review Result |
| --- | --- |
| Home Page | PASS |
| Product Catalogue | PASS |
| Product Detail Page | PASS |
| Shopping Bag | PASS |
| Checkout | PASS |
| Payment Status Pages | PASS |
| Customer Account | PASS |
| Header and Navigation | PASS |
| Footer | PASS |

##### Significant Design Differences

| Page or component | Implemented refinement and rationale |
| --- | --- |
| Home Page | Responsive category cards provide direct access to filtered catalogue results, retaining the original category navigation intention. |
| Product Catalogue | Vertical mobile cards were retained instead of the initially considered horizontal layout; consistent image containers preserve product proportions. |
| Product Detail Page | Selectable thumbnails update the main image without reloading the page; stable image containers prevent layout shifts. |
| Shopping Bag | A compact responsive item grid and a sticky summary on large screens improve access to totals and checkout. |
| Checkout | Numbered contact and delivery sections, inline validation and a responsive order summary clarify the payment journey. |
| Payment Status Pages | Separate confirmed, pending and cancelled states provide appropriate feedback and navigation. |
| Customer Account | A unified My Profile page replaces the proposed separate dashboard and sidebar, reducing navigation steps. |
| Header and Navigation | Sticky navigation and an always-accessible shopping bag with an overlapping count badge improve access across screen sizes. |
| Footer | The shared footer retains consistent branding and includes the demonstration store disclaimer. |

The final implementation retains the required functionality while incorporating justified usability and responsive design improvements.

The original wireframes are retained as evidence of the initial design and planning process.

**Status:** Task 4.5 completed — visual wireframe comparison.


### 5. Surface

The Surface plane establishes the visual identity of KiteSurf Store. The design direction was selected during PLAN02 to create a clear, consistent and accessible shopping experience inspired by coastal environments and kitesurfing.

#### Visual Design Reference

The visual design reference illustrates the proposed homepage, product detail page, shopping bag, checkout, header, footer and reusable interface elements. It is a concept mockup rather than a screenshot of implemented functionality.

![KiteSurf Store visual design concept and style guide](assets/readme/images/kitesurf-store-visual-design.webp)

The final website was built with Django templates, Bootstrap 5 and custom CSS. Components shown in the concept image are illustrative; only functionality defined in the prioritised user stories is in scope. In particular, reviews, newsletter subscriptions and other decorative example features are not planned requirements.

#### Colour Palette

A light **Coastal Minimal** palette was selected, using teal as the primary brand colour, complemented by slate and neutral backgrounds. Sky blue was included in the original design concept.

| Role | Colour | HEX | Intended Use |
| --- | --- | --- | --- |
| Primary | Teal | `#007F86` | Primary buttons, links and brand accents |
| Secondary | Slate | `#475569` | Secondary interface details and icons |
| Background | Cool White | `#F8FAFC` | Main page backgrounds |
| Surface | White | `#FFFFFF` | Cards, forms and content panels |
| Headings | Charcoal | `#1E293B` | Headings and prominent text |
| Body Text | Dark Grey | `#334155` | Paragraphs, labels and descriptions |

White or near-white backgrounds dominate the interface. Contrast and interactive states are included in the accessibility review.

#### Typography

**Inter** is used for headings, navigation, buttons, form labels and body text. The Inter variable font is self-hosted in `static/fonts/InterVariable.woff2` rather than loaded from a third-party font CDN.

The font was integrated during PLAN06 and its delivery through Amazon S3 was verified in the browser. The SIL Open Font License 1.1 is retained in `static/fonts/LICENSE.txt`.

The original design specified the following type hierarchy:

| Element | Original Design Style |
| --- | --- |
| Main page heading (H1) | Inter Bold, approximately 48px on desktop |
| Section heading (H2) | Inter SemiBold, approximately 32px on desktop |
| Subheading (H3) | Inter SemiBold, approximately 24px on desktop |
| Body text | Inter Regular, approximately 16px |

Font sizes scale responsively for smaller screens.

#### Branding and Logo

The KiteSurf Store logo was created with **OpenAI ChatGPT image generation** using project-specific instructions. The concept depicts a kitesurfer, kite and waves in the brand's teal colour. Two versions were generated: a horizontal logo with the **KiteSurf Store** wordmark and a standalone symbol without text.

The logos are AI-generated raster artwork with transparent backgrounds. The primary logo is used in the website header; both original designs are retained below.

No existing third-party logo was intentionally copied. AI-generated artwork is not guaranteed to be unique, and references to real equipment brands in the design concept do not imply affiliation or endorsement.

**Primary Logo**

<img src="assets/readme/images/logo.webp" alt="KiteSurf Store Primary Logo" width="400">

**Compact Logo**

<img src="assets/readme/images/logo-compact.webp" alt="KiteSurf Store Compact Logo" width="120">

#### Interface Components

Bootstrap 5 provides the base for navigation, responsive grids, buttons, cards, forms and feedback messages. A custom stylesheet applies the selected palette, Inter typography and consistent spacing.

- **Header:** Light navigation bar with the brand logo, catalogue navigation, account access and shopping bag access.
- **Buttons:** Teal primary actions, outlined secondary actions and clearly visible hover, focus and disabled states.
- **Product cards:** Product image, name, price and availability, with clear navigation to product details.
- **Forms:** Consistent labels, inputs and validation messages.
- **Shopping bag and checkout:** Clear order totals, quantity controls and prominent checkout actions.
- **Footer:** Brand identity and relevant site navigation, without introducing features outside the agreed scope.

#### Responsive Design and Accessibility

The interface follows a mobile-first approach using Bootstrap 5 responsive utilities and layouts. Navigation, product grids, forms and checkout content adapt to mobile, tablet and desktop screens.

Accessibility considerations include semantic HTML, meaningful image alternatives, keyboard navigation, visible focus indicators, associated form labels, validation feedback and colour contrast. Verification evidence is recorded in [TESTING.md](TESTING.md); the design reference alone does not establish accessibility compliance.

#### Design Scope

The wireframes and visual design concept are planning artefacts. Optional elements appearing in these images do not become project requirements. Implementation remains governed by the [User Stories and Prioritisation](#user-stories-and-prioritisation) section; price sorting (US22), related products (US23) and Google sign-in (US29) are excluded from the final scope.

---

## Database Design

KiteSurf Store uses a relational database designed to support product management, customer accounts, saved delivery addresses and online orders.

The database design includes the following custom Django models:

- `Category`
- `Product`
- `ProductImage`
- `CustomerProfile`
- `DeliveryAddress`
- `Order`
- `OrderItem`

Django's built-in `User` model handles authentication and is linked to `CustomerProfile` through a one-to-one relationship. The account, address and order models are implemented.

### Django Application Architecture

| Application | Responsibility |
| --- | --- |
| `products` | Product catalogue, categories, images, search, filtering and product details. |
| `accounts` | Customer profiles, saved delivery address CRUD, account deletion and customer order history. Authentication is integrated with django-allauth. |
| `bag` | Session-based shopping bag, quantity validation and totals. |
| `checkout` | Checkout, order records, Stripe payment sessions, webhooks and order confirmation. |

The applications separate catalogue discovery, customer account management, shopping bag operations and payment processing into distinct responsibilities. This keeps related functionality together and supports independent maintenance and testing. The `config` package provides shared project settings and URL configuration.

### Entity Relationship Diagram

![KiteSurf Store Entity Relationship Diagram](assets/readme/images/erd.webp)

The diagram records the original seven custom entities, their fields, types and relationships. Comparison with the implemented Django models confirms that the listed custom fields are present. The following clarifications complete the schema documentation where the original diagram is simplified:

- All custom `id` primary keys are Django `BigAutoField` fields, rather than ordinary integer fields as labelled in the diagram.
- `CustomerProfile.user` is a unique one-to-one foreign key to Django's built-in `User` model (`CASCADE`); the authentication entity is not drawn separately. Django manages its standard identity, password, permission and group fields.
- `Order.phone_number` is optional (`blank=True`); `Order.email` uses Django's `EmailField` (maximum 254 characters).
- `Order.delivery_cost` defaults to zero; `Order.status` defaults to `PENDING` and uses the five choices listed below. `order_number` is unique, non-editable and generated from a UUID.
- Database constraints require `Product.price > 0`, `OrderItem.quantity > 0` and `OrderItem.price > 0`. Product stock is non-negative. A conditional unique constraint allows at most one primary image per product.
- The default delivery address is managed by application logic, not a database uniqueness constraint.

### Database Relationships

- **Category → Product:** One category can contain multiple products (`PROTECT`).
- **Product → ProductImage:** One product can have multiple images (`CASCADE`). Product images are stored in Amazon S3.
- **Product → OrderItem:** Products referenced by orders are protected from deletion (`PROTECT`).
- **User → CustomerProfile:** Each registered customer has one profile.
- **CustomerProfile → DeliveryAddress:** Customers can save multiple delivery addresses (`CASCADE`).
- **CustomerProfile → Order:** Customers can have multiple orders. Guest orders do not require an account (`SET_NULL`).
- **Order → OrderItem:** Each order contains purchased products (`CASCADE`).

### Implemented Data Schema

The following tables describe all seven custom models. Each has an automatically generated `id` (`BigAutoField`, primary key). Fields are required unless identified as optional; `blank=True` permits empty form values, while `null=True` permits database NULL values. Monetary fields use GBP and `DecimalField(max_digits=10, decimal_places=2)`.

#### Category

Defined in `products/models.py`. Organises equipment into categories.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `name` | CharField(100), unique | Category name |
| `slug` | SlugField(50), unique | URL-friendly category identifier |
| `description` | TextField, optional | Category description |

Categories are ordered alphabetically by name.

#### Product

Defined in `products/models.py`. Stores catalogue information, pricing and stock.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `category` | ForeignKey(Category), PROTECT | Product category |
| `sku` | CharField(50), unique | Stock keeping identifier |
| `name` | CharField(200) | Product name |
| `description` | TextField | Product description |
| `price` | DecimalField(10, 2), greater than zero | Unit price |
| `stock` | PositiveIntegerField, default 0 | Available quantity, non-negative |
| `is_active` | BooleanField, default True | Public catalogue visibility |
| `created_at` | DateTimeField, auto_now_add | Creation timestamp |
| `updated_at` | DateTimeField, auto_now | Modification timestamp |

Products are ordered newest first. Detail pages use database IDs rather than product slugs. The `primary_image` property returns the designated primary image, the first available image if none is designated, or `None` if no images exist. The `is_available` property requires an active product with stock greater than zero. Active out-of-stock products remain visible; inactive products are excluded from the public catalogue.

#### ProductImage

Defined in `products/models.py`. Supports multiple images per product.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `product` | ForeignKey(Product), CASCADE | Associated product |
| `image` | ImageField, upload_to="products/" | Image storage reference |
| `is_primary` | BooleanField, default False | Primary image flag |

A conditional unique constraint permits at most one primary image per product. Images use Amazon S3 in the deployed application. Deleting a product cascades to its related image database records.

#### CustomerProfile

Defined in `accounts/models.py`. Extends Django's built-in authentication user.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `user` | OneToOneField(User), CASCADE | Unique association with the authentication account |

The profile is created through a `post_save` signal. Names and email are stored on Django's User model rather than duplicated in the profile.

#### DeliveryAddress

Defined in `accounts/models.py`. Stores reusable customer delivery details.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `profile` | ForeignKey(CustomerProfile), CASCADE | Address owner |
| `full_name` | CharField(150) | Recipient name |
| `address_line_1` | CharField(255) | Primary address line |
| `address_line_2` | CharField(255), optional | Additional address line |
| `city` | CharField(100) | Town or city |
| `county` | CharField(100), optional | County |
| `postcode` | CharField(8) | UK postcode |
| `phone_number` | CharField(20), optional | Contact telephone |
| `is_default` | BooleanField, default False | Preferred delivery address |

UK postcode validation, address ownership and default-address selection are enforced through application logic.

#### Order

Defined in `checkout/models.py`. Stores checkout snapshots, totals and payment information.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `customer` | ForeignKey(CustomerProfile), SET_NULL, nullable and optional | Registered customer, if applicable |
| `order_number` | CharField(32), unique, non-editable | UUID-derived uppercase order reference |
| `full_name` | CharField(150) | Recipient name at checkout |
| `email` | EmailField(254) | Order contact email |
| `phone_number` | CharField(20), optional | Contact telephone |
| `address_line_1` | CharField(255) | Primary delivery address line |
| `address_line_2` | CharField(255), optional | Additional delivery address line |
| `city` | CharField(100) | Town or city |
| `county` | CharField(100), optional | County |
| `postcode` | CharField(8) | Delivery postcode |
| `order_total` | DecimalField(10, 2) | Merchandise subtotal |
| `delivery_cost` | DecimalField(10, 2), default 0 | Delivery charge |
| `grand_total` | DecimalField(10, 2) | Total including delivery |
| `status` | CharField(20), choices, default PENDING | Order processing state |
| `stripe_session_id` | CharField(255), unique, nullable and optional | Stripe Checkout Session reference |
| `stripe_payment_intent_id` | CharField(255), unique, nullable and optional | Stripe payment reference |
| `created_at` | DateTimeField, auto_now_add | Creation timestamp |
| `updated_at` | DateTimeField, auto_now | Modification timestamp |

The order number is generated when absent during saving. Contact and delivery information is retained independently of saved addresses and customer accounts. The five status choices and payment transitions are described under Data Integrity and Payment Handling below.

#### OrderItem

Defined in `checkout/models.py`. Preserves purchased product information.

| Field | Type and constraints | Purpose |
| --- | --- | --- |
| `order` | ForeignKey(Order), CASCADE | Associated order |
| `product` | ForeignKey(Product), PROTECT | Referenced catalogue product |
| `product_name` | CharField(200) | Product name at purchase |
| `quantity` | PositiveIntegerField, greater than zero | Purchased quantity |
| `price` | DecimalField(10, 2), greater than zero | Unit price at purchase |

Database check constraints require positive quantity and price. Stored names and prices preserve historical purchase information when catalogue details change.

### Design Decisions

- Each equipment size is represented by a separate `Product` record.
- Product availability is determined by `stock` and `is_active`.
- Products can have multiple images, with one primary image per product.
- Shopping bag contents are stored in Django Sessions rather than a database model.
- `DeliveryAddress` supports customer-facing CRUD with ownership checks.
- Orders preserve delivery details, product names, prices and quantities.
- Guest checkout is supported through an optional relationship between `Order` and `CustomerProfile`.
- Stripe Test Mode is used for simulated payments.
- Order statuses include `PENDING`, `PAID`, `CANCELLED`, `EXPIRED` and `STOCK_ISSUE`.

### Data Integrity and Payment Handling

Django ORM relationships and database constraints maintain data consistency.

Product availability and quantities are checked on the server before checkout. Pending orders do not reserve stock. After Stripe confirms payment through a verified webhook, the application checks current stock again and deducts it inside a database transaction.

Order statuses are:

- `PENDING` — Awaiting payment confirmation.
- `PAID` — Payment verified and stock successfully deducted.
- `STOCK_ISSUE` — Stripe has confirmed payment, but insufficient stock prevents order completion. No stock is deducted for that order, and administrative intervention is required.
- `CANCELLED` — Status available for administrative or future cancellation workflows.
- `EXPIRED` — Stripe Checkout Session expiration confirmed during a subsequent checkout attempt.

The webhook uses row-level locking (`select_for_update()`), validates the combined quantity for each product across order items, and performs all-or-nothing stock deductions. Idempotent order status checks prevent repeat deductions on duplicate webhook delivery. The browser return URL cannot independently mark an order paid.

**Known limitation:** Two customers can reach Stripe Checkout for the final available item because stock is not reserved before payment. If both payments succeed, one order may become `STOCK_ISSUE`. Such orders require administrative review.

Concurrent stock deduction was verified separately using an isolated PostgreSQL database. Two concurrent webhook requests attempted to process orders for the same final unit of stock. One order became `PAID`, the other became `STOCK_ISSUE`, and the remaining stock was zero. This targeted verification complements the standard SQLite automated test suite.

Historical orders preserve product names, quantities, prices and delivery details independently of subsequent changes to products, saved addresses or customer accounts.

---

## Development Process

GitHub Issues, Projects and milestones tracked prioritised requirements, implementation tasks and acceptance criteria throughout development. Feature branches, pull requests and Conventional Commits preserve the development history. M1–M5 are closed.

### Development History

The following chronology summarises development recorded in Git commits and merges. Dates refer to documented implementation or integration milestones, not necessarily the first day of work. All dates are in 2026.

| Date | Stage | Delivered work |
| --- | --- | --- |
| 3–5 November | Planning and UX | Project goals, user stories, scope, sitemap, wireframes, visual design and ERD |
| 7–9 November | Environment setup | Django, PostgreSQL and AWS S3 configuration |
| 10 November | PLAN05 | Catalogue models, constraints, Django Admin and S3 media integration |
| 11 November | PLAN06 | Shared layout and design system |
| 12 November | PLAN07 | Catalogue, search and category filtering |
| 17 November | PLAN08 | Product details and image fallback |
| 23 November | FEAT01 | Session-based shopping bag |
| 25 November | FEAT02 | Customer accounts and saved addresses |
| 1 December | FEAT03 | Checkout, Stripe, stock handling and emails |
| 2 December | FEAT04 | Customer order history and ownership checks |
| 3–4 December | FINAL01 | Gallery, homepage, catalogue and code-quality refinements |
| 7–9 December | Final documentation and review | Documentation refinement and assessment preparation; security, resource checks, wireframe review and font verification committed on 8 December |

### Test-Driven Development

Where practical, development followed **RED → GREEN → REFACTOR**: define expected behaviour in a failing test, implement the minimum required behaviour, then improve the implementation while retaining passing tests. Existing tests and targeted manual checks support integration and closure. Optional stories were deferred to protect the mandatory scope.

See the [GitHub issues](https://github.com/ShvetsViktor/kitesurf-store/issues) and [TESTING.md](TESTING.md) for detailed implementation history and verification evidence.

## Features

The implemented functionality is demonstrated alongside the [User Stories](#user-stories-and-prioritisation). The following summary explains the main customer and administration workflows.

| Feature | User value |
| --- | --- |
| Homepage and navigation | Category navigation, responsive menus, shopping bag access and feedback messages. |
| Product catalogue | Browse active products, search by name, filter by category and see stock availability. |
| Product details | View product information, switch gallery images and select quantities within available stock. |
| Shopping bag | Add, update and remove products; retain selections in the session and calculate totals using current database prices. |
| Customer accounts | Register, verify email, log in, reset passwords, update profiles and delete accounts with password confirmation. |
| Saved delivery addresses | Create, view, edit and delete UK addresses; select a default address and reuse saved details at checkout. |
| Checkout and payments | Guest and registered checkout, validated contact and delivery details, free UK delivery and hosted Stripe Test Mode card payments. |
| Payment feedback | Verified payment confirmation, cancellation feedback, restored checkout details and order confirmation emails. |
| Order history | Authenticated customers can view their own orders, including paid orders, and order details. |
| Django administration | Manage categories, products, images and orders through the protected administration interface. |
| Error pages | Branded 404 and 500 pages provide clear feedback without exposing technical exception details. |

Card details are handled by Stripe, not stored by KiteSurf Store. Server-side validation, matching open checkout session reuse and verified webhook processing protect order integrity. The browser return URL cannot confirm payment independently. Confirmation emails are sent after successful payment and stock deduction; delivery failures are logged without reversing the transaction. No real payments or physical fulfilment take place.

### Personal Data Retention

Account deletion removes the Django user, associated customer profile and saved addresses. Historical orders retain contact and delivery details, purchased product information, totals and payment references for transaction integrity and reconciliation. The customer relationship is set to NULL; orders are not automatically linked to a new account with the same email. Account deletion does not anonymise historical orders. A real production store would require an appropriate retention schedule.

## Testing

[TESTING.md](TESTING.md) contains the complete recorded testing evidence, including automated tests, manual scenarios, validation, responsive and accessibility checks, Lighthouse, security and deployment verification. The recorded regression includes 258 Python tests and 10 JavaScript tests passing.

## Bugs

| Issue | Defect | Cause | Fix | Status |
| --- | --- | --- | --- | --- |
| [#56](https://github.com/ShvetsViktor/kitesurf-store/issues/56) | BUG01 — Prevent Duplicate Checkout Submissions | Form allowed repeated submissions during payment processing. | Submission guard, disabled payment button, processing feedback and matching Stripe session reuse. | Closed |
| [#57](https://github.com/ShvetsViktor/kitesurf-store/issues/57) | BUG02 — Prevent Product Gallery Layout Shift | Main image container changed dimensions with image aspect ratio. | Consistent aspect ratio, `object-fit: contain` and standardised thumbnails. | Closed |
| [#58](https://github.com/ShvetsViktor/kitesurf-store/issues/58) | BUG03 — Restore Checkout Details After Payment Cancellation | Checkout GET used default account details instead of the previous pending order. | Restore session-associated order details for guest and registered customers while retaining saved address selection. | Closed |
| [#63](https://github.com/ShvetsViktor/kitesurf-store/issues/63) | BUG04 — Keyboard focus lost after adding a product to the shopping bag in Safari | Temporarily disabling the focused Add to Bag button during an asynchronous request caused focus loss. | Preserve and restore focus when the button remains enabled; targeted browser regression passed. | Closed |

These issues record defects identified during development and final verification. Verification evidence is documented in the linked issues and [TESTING.md](TESTING.md).

## Technologies Used

| Technology | Purpose |
| --- | --- |
| [Python 3.12.11](https://www.python.org/) and [Django 5.2.19](https://www.djangoproject.com/) | Backend development |
| HTML5, CSS3, Django Templates, [Bootstrap 5.3.3](https://getbootstrap.com/docs/5.3/getting-started/introduction/) and JavaScript | Responsive, server-rendered interface |
| [django-allauth](https://docs.allauth.org/en/latest/) | Authentication, email verification and password reset |
| [Neon PostgreSQL](https://neon.com/), Psycopg and dj-database-url | Application database and connection configuration |
| SQLite in-memory | Isolated automated testing |
| [Heroku](https://www.heroku.com/) and Gunicorn | Application hosting and production server |
| [Amazon S3](https://aws.amazon.com/s3/), django-storages and boto3 | Static and media storage |
| [Stripe](https://docs.stripe.com/) Test Mode and Python SDK | Checkout, payments and webhook verification |
| Gmail SMTP | Transactional emails |
| [Inter](https://rsms.me/inter/) | Self-hosted typography |
| [Pillow](https://python-pillow.org/) and [cwebp](https://developers.google.com/speed/webp/docs/cwebp) | Image resizing, conversion and compression |
| FontTools 4.69.1 and Brotli 1.2.1 | WOFF2 font subsetting |
| [RealFaviconGenerator](https://realfavicongenerator.net/) | Favicon generation and validation |
| Git and GitHub | Version control and project management |
| pytest and pytest-django | Python automated testing |
| Node.js, npm, Jest and jest-environment-jsdom | JavaScript automated testing |
| pycodestyle, Pyflakes and JSHint | Code quality checks |
| Chrome DevTools and Lighthouse | Browser inspection, performance and accessibility auditing |

Development and production use Neon PostgreSQL; automated tests use in-memory SQLite by default. Dependency versions are recorded in `requirements.txt` and `package.json`.

## Security and Data Protection

Sensitive settings are managed through environment variables.

The following files and directories are excluded from version control:

- `.env`, `env.py` and other local environment files
- `.venv/`
- `__pycache__/`
- Local SQLite database files
- Generated static and media files
- `local_assets/` — original asset backups and local font optimisation tools

Django's development mode is controlled by the `DEVELOPMENT` environment variable.

The production environment does not define this variable, keeping Django debug mode disabled. Heroku release `v42` was checked on 8 December 2026 and returned `DEBUG: False`; this was reconfirmed on release `v44` on 9 December.

### Production Security Hardening — 8 December 2026

The production security configuration in `config/settings.py` includes:

| Setting | Value | Purpose |
| --- | --- | --- |
| `SECURE_PROXY_SSL_HEADER` | `('HTTP_X_FORWARDED_PROTO', 'https')` | Recognise HTTPS forwarded by the Heroku reverse proxy |
| `SECURE_SSL_REDIRECT` | `True` | Redirect insecure HTTP requests to HTTPS |
| `SESSION_COOKIE_SECURE` | `True` | Restrict session cookies to HTTPS |
| `CSRF_COOKIE_SECURE` | `True` | Restrict CSRF cookies to HTTPS |
| `SECURE_HSTS_SECONDS` | `3600` | Apply an initial one-hour HSTS policy |

These settings are enabled when `DEBUG` is false and the command is not detected as `manage.py test` or `pytest` by the existing command-line test detection pattern. Local development with `DEVELOPMENT=1` and the standard automated test commands retain their existing behaviour.

The proxy setting assumes that the trusted Heroku router controls the forwarded protocol header. HSTS subdomain enforcement and browser preload are intentionally not enabled; the application does not require either policy. The corresponding Django warnings W005 and W021 remain visible and are not silenced.

The local production-configuration check and regression suites passed. Release-specific HTTPS and cookie verification is documented in [TESTING.md](TESTING.md#django-deployment-check).

The Git credential review on 8 December 2026 confirmed the exclusion of `.env`, `env.py` and `.venv/`. No matching confidential filenames or exposed credentials were detected in the reviewed Git history (206 commits scanned). See [TESTING.md](TESTING.md#git-credential-review--8-december-2026) for the scope and results.

## Performance and Asset Optimisation

### Static Asset and Performance Optimisation — 3 December 2026

The homepage and shared static assets were refined following a local mobile Lighthouse performance score of 80. The changes preserve the existing design and functionality while reducing unnecessary downloads.

- Replaced the homepage placeholder with an AI-generated kitesurfing lifestyle hero image, with descriptive alternative text, explicit dimensions and high fetch priority.
- Added responsive WebP hero variants (400 × 225, 800 × 450 and 1200 × 675 pixels) using `srcset` and `sizes`; the original 1672 × 941 image is retained.
- Resized the primary logo to 432 × 144 pixels and removed the unused compact logo from the application static directory and its unused CSS rule.
- Added 360 × 240 WebP category variants alongside the existing 600 × 400 images, with responsive source selection and fallback handling.
- Subset the self-hosted Inter variable WOFF2 font to Latin characters and selected combining marks, punctuation, currency and other symbols, retaining the existing CSS font configuration and licence file.
- Enabled 24-hour browser caching for S3 static assets (see [AWS S3 Configuration](#aws-s3-configuration)).

Pillow was used for offline image optimisation. FontTools 4.69.1 and Brotli 1.2.1 were installed in a separate virtual environment under `local_assets/`, which also contains original asset backups and is excluded from Git. No new application runtime dependencies were introduced.

Detailed asset sizes and Lighthouse results are recorded in [TESTING.md](TESTING.md#performance-testing).

## Deployment

KiteSurf Store is deployed to Heroku.

**Live Application:** https://kitesurf-store-0b61f643c595.herokuapp.com/

**Hosting Platform:** Heroku
**Application Server:** Gunicorn
**Static and Media Storage:** Amazon S3
**Initial Deployment:** 9 November 2026

The initial deployment verified Gunicorn startup, Django Admin and static asset delivery through Amazon S3. The development and deployment history is recorded in [Development Process](#development-process).

### Local Setup

To run the project locally:

1. Clone the repository:

   ```bash
   git clone https://github.com/ShvetsViktor/kitesurf-store.git
   cd kitesurf-store
   ```

2. Create a Python 3.12.11 virtual environment:

   ```bash
   python3.12 -m venv .venv
   ```

3. Activate the virtual environment:

   **macOS / Linux:**

   ```bash
   source .venv/bin/activate
   ```

   **Windows:**

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the project root and configure the required environment variables:

   ```dotenv
   SECRET_KEY=your-django-secret-key
   DATABASE_URL=your-neon-postgresql-connection-string
   DEVELOPMENT=1
   ```

   Replace the placeholder values with your own credentials.

   The `.env` file is excluded from version control and must never be committed to GitHub.

6. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

   The development server uses the PostgreSQL database configured through `DATABASE_URL`.

### Stripe Configuration

Configure the following environment variables to enable simulated payments:

```dotenv
STRIPE_SECRET_KEY=your-stripe-test-secret-key
STRIPE_WEBHOOK_SECRET=your-stripe-webhook-signing-secret
```

Use Stripe Test Mode credentials only. For local development, Stripe CLI can forward events to Django:

```bash
stripe listen --forward-to localhost:8000/checkout/webhook/
```

Use the signing secret provided by Stripe CLI locally. The deployed application requires its own webhook endpoint and signing secret configured through the Stripe Dashboard and Heroku Config Vars.

The application processes `checkout.session.completed` and verifies payment status, currency and amount. Only card payments are enabled in the configured demonstration checkout.

### Email Configuration

SMTP delivery supports account verification, password reset and paid-order confirmation emails.

```dotenv
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email-address
EMAIL_HOST_PASSWORD=your-google-app-password
DEFAULT_FROM_EMAIL="KiteSurf Store <your-email-address>"
```

The configured Gmail account uses a Google App Password. Keep all credentials outside version control. The application defaults to Django's console email backend when SMTP is not configured. Automated tests use Django's in-memory email backend to prevent real email delivery.

SMTP delivery was verified locally on 1 December 2026. SMTP was also configured and verified on Heroku on 1 December 2026.

### Database Configuration

The application uses Neon PostgreSQL, a managed cloud PostgreSQL service.

Database credentials are stored in environment variables rather than committed to the repository.

Django loads the local `.env` file using `python-dotenv` and configures the database connection using `dj-database-url`.

Initial Django migrations have been applied successfully to the development PostgreSQL database.

### Automated Testing

See [TESTING.md](TESTING.md) for commands, test scope, historical results and final verification. The 4 December consolidated run passed 258 Python tests, 24 subtests and 10 JavaScript tests. Subsequent security and AWS configuration checks are recorded there.

### AWS S3 Configuration

Amazon S3 is configured for website static assets and uploaded product images. In **Django 5.2**, storage backends are configured using `STORAGES` rather than the removed `STATICFILES_STORAGE` and `DEFAULT_FILE_STORAGE` settings.

#### AWS Resources and Access

- S3 bucket created and configured.
- IAM policy created to permit the required S3 operations.
- Dedicated IAM user created, with the policy attached directly.
- AWS access credentials stored as Heroku Config Vars rather than committed to Git.
- Public website assets are served from S3; personal customer data must not be stored in the public asset locations.

Bucket permissions, ownership and CORS were configured during setup. Access should be limited to what is necessary and reviewed before production use.

#### Django Storage Backends

The project uses `boto3`, `django-storages` and custom `StaticStorage` and `MediaStorage` backends.

When `USE_AWS` is enabled, Django's `STORAGES` setting routes collected static files to the S3 `static/` prefix and uploaded product images to the `media/products/` prefix.

Product image uploads and retrieval have been manually verified through Django Admin.

`AWS_STORAGE_BUCKET_NAME` and `AWS_S3_REGION_NAME` are required environment variables when `USE_AWS` is present. The configured bucket and region are `kitesurf-store` and `eu-west-2`. The S3 domain and asset URLs are derived from the configured bucket.

#### Static Asset Browser Caching — 3 December 2026

The `staticfiles` backend in `config/settings.py` now sets `object_parameters` to `{'CacheControl': 'public, max-age=86400'}`. This enables browser caching of static assets for 24 hours without applying the setting to the media backend.

An ordinary `collectstatic --noinput` run skipped 156 unchanged files. Existing objects under the S3 `static/` prefix were therefore updated using boto3 self-copy operations with `MetadataDirective="REPLACE"`, retaining existing custom metadata and common content headers. No explicit deletion was performed and the `media/` prefix was not targeted.

The logo URL subsequently returned HTTP 200 with `Cache-Control: public, max-age=86400`, unchanged ETag, content type and content length. Future static uploads use the configured cache policy. Existing filenames are not content-versioned, so returning visitors may retain older assets for up to 24 hours.

### Heroku Deployment Guide

The following procedure describes a fresh deployment using the current source configuration. Use your own service accounts, credentials and resource names. The existing deployment uses the `heroku-24` stack, the classic `heroku/python` buildpack and one Eco web dyno. Python 3.12 is selected by `.python-version`; dependencies are pinned in `requirements.txt`. The `Procfile` starts `gunicorn config.wsgi:application`.

**1. Prepare the repository and Heroku application**

Install Git and the Heroku CLI, and create accounts for Heroku, Neon, AWS, Stripe and the SMTP provider. Clone the repository and create a new Heroku application:

```bash
git clone https://github.com/ShvetsViktor/kitesurf-store.git
cd kitesurf-store
heroku login
heroku create YOUR_APP_NAME --stack heroku-24
heroku buildpacks:set heroku/python --app YOUR_APP_NAME
```

Replace `YOUR_APP_NAME` throughout with your unique application name. The existing `ALLOWED_HOSTS` permits Heroku subdomains; review this setting if using a custom domain.

**2. Prepare Neon PostgreSQL**

Create a Neon project and database, obtain its PostgreSQL connection string with SSL enabled, and use it as `DATABASE_URL`. Use a separate database for an independent deployment. See [Database Configuration](#database-configuration).

**3. Prepare AWS S3**

Create a uniquely named S3 bucket in your chosen region and a dedicated IAM identity with only the permissions needed to list the bucket and read, upload and manage application objects. Configure bucket ownership, permissions and CORS for the required asset delivery. Permit public read access only to intended public static and product media objects; do not permit public writes or expose customer data. Configure CORS for the deployed origin where required, including cross-origin font delivery. See [AWS S3 Configuration](#aws-s3-configuration).

**4. Configure Heroku environment variables**

In the Heroku Dashboard, open the application Settings and configure the following Config Vars before the first build. Values below are examples or descriptions, not actual credentials.

| Variable | Value / purpose |
| --- | --- |
| `SECRET_KEY` | Unique, securely generated Django secret key |
| `DATABASE_URL` | Neon PostgreSQL connection string with SSL enabled |
| `USE_AWS` | `True` (presence enables S3) |
| `AWS_STORAGE_BUCKET_NAME` | Your S3 bucket name |
| `AWS_S3_REGION_NAME` | Your bucket region, e.g. `eu-west-2` |
| `AWS_ACCESS_KEY_ID` | Dedicated IAM access key ID |
| `AWS_SECRET_ACCESS_KEY` | Dedicated IAM secret access key |
| `STRIPE_SECRET_KEY` | Stripe Test Mode secret key |
| `STRIPE_WEBHOOK_SECRET` | Signing secret for the deployed webhook endpoint |
| `EMAIL_BACKEND` | `django.core.mail.backends.smtp.EmailBackend` |
| `EMAIL_HOST` | `smtp.gmail.com` |
| `EMAIL_PORT` | `587` |
| `EMAIL_USE_TLS` | `True` |
| `EMAIL_HOST_USER` | SMTP account email address |
| `EMAIL_HOST_PASSWORD` | Google App Password |
| `DEFAULT_FROM_EMAIL` | `KiteSurf Store <your-email-address>` |

Do not define `DEVELOPMENT` on Heroku. To disable S3 in a local environment, remove `USE_AWS` rather than setting it to `False`. Never commit credentials or publish Config Var values. See [Environment Variables and Security](#security-and-data-protection).

**5. Configure Stripe and SMTP**

In Stripe Test Mode, create a webhook endpoint using the new application's HTTPS URL followed by `/checkout/webhook/`. Subscribe to `checkout.session.completed` and store the endpoint's signing secret in `STRIPE_WEBHOOK_SECRET`. The local Stripe CLI signing secret is not interchangeable with the deployed endpoint secret. Use only simulated payments. See [Stripe Configuration](#stripe-configuration).

Configure Gmail SMTP using an account with two-step verification and a Google App Password, as described in [Email Configuration](#email-configuration).

**6. Deploy the application**

Deploy the intended `main` revision using the Heroku Git remote created above:

```bash
git checkout main
git push heroku main
```

The Python buildpack installs the pinned dependencies and normally runs Django `collectstatic` during the build. With S3 enabled, static files are collected into the configured bucket. Review the build output for errors and confirm that the web dyno starts. Alternatively, the Heroku Deploy tab can be connected to the GitHub repository and used to deploy `main`.

**7. Apply migrations and initialise the catalogue**

The current `Procfile` has no release-phase migration command. Run migrations manually after the initial deployment and after subsequent deployments that introduce migrations:

```bash
heroku run --app YOUR_APP_NAME -- python manage.py migrate
heroku run --app YOUR_APP_NAME -- python manage.py createsuperuser
```

Create the superuser only when needed. Sign in to `/admin/` over HTTPS and populate categories, products, stock and product images. A new database and bucket do not automatically contain the existing demonstration catalogue.

**8. Verify static and media storage**

Confirm that the build collected static assets into `static/` and that uploaded product images are stored under `media/products/`. If static collection needs to be run manually, use:

```bash
heroku run --app YOUR_APP_NAME -- python manage.py collectstatic --noinput
```

Check representative storefront and admin assets and product images in the browser. The configured static cache policy is 24 hours; unchanged existing objects may retain their previous metadata.

**9. Post-deployment verification**

```bash
heroku releases --app YOUR_APP_NAME
heroku ps --app YOUR_APP_NAME
heroku run --app YOUR_APP_NAME -- python manage.py check --deploy
heroku run --app YOUR_APP_NAME -- python manage.py showmigrations
heroku run --app YOUR_APP_NAME -- python manage.py shell -c "from django.conf import settings; print('DEBUG:', settings.DEBUG)"
```

Record the deployed release and matching Git commit. Confirm `DEBUG=False`, applied migrations, HTTPS redirection, HSTS and secure cookie attributes. Review any deployment warnings against the documented security policy. Verify storefront navigation, catalogue and bag, authentication and email delivery, and Stripe test payment success, decline and cancellation. Confirm successful webhook delivery and paid-order processing without real payments. Record actual results in [TESTING.md](TESTING.md).

This guide is based on the existing deployment configuration; a separate fresh deployment using these instructions has not been performed.

### Production Release Verification

Heroku release `v42`, deployed on 4 December 2026 at 00:51 UTC, was verified against the corresponding Git commit on the `main` branch following the merge of PR #60.

The deployed commit `962c7670` matched the verified repository commit, and the local working tree was clean.

Detailed release verification evidence is documented in [TESTING.md](TESTING.md#production-release-verification).

On 8 December 2026, adding the two AWS configuration variables created Heroku release `v43` and restarted the application. This was a configuration-only release, not a deployment of the updated source code.

On 9 December 2026 at 15:48:17 UTC, release `v44` deployed PR #62 from `main`, matching Git commit `5c04506957d156da5b4f5b29405e774a9116f4b3`. Production security checks confirmed DEBUG disabled, HTTPS redirection, HSTS and secure cookie settings. All three Stripe Test Mode scenarios (success, decline and cancellation) passed. Representative S3 font delivery and cache headers were confirmed. Detailed evidence is recorded in [TESTING.md](TESTING.md).

Accessibility corrections were deployed in v45 and v46. BUG04 was corrected in v47 (`c25738d0`) and verified in production Safari. On 9 December 2026 at 18:49:12 UTC, release v48 matched main commit `cf60ef14d35031dc47ace62416015cfd9568bc08`; the web dyno was up. Actual session cookie attributes and representative S3 CSS, JavaScript and WebP media delivery were verified. Detailed evidence and limitations are recorded in [TESTING.md](TESTING.md#production-release-verification). These release records are historical verification evidence, not a claim that v48 is the latest release.

## Known Limitations and Future Enhancements

- Pending orders do not reserve stock before payment.
- Abandoned checkout sessions are not automatically expired in the local database through webhook events.
- Session reuse reduces repeated order creation but does not provide comprehensive protection against simultaneous checkout submissions.
- Dedicated checkout rate limiting is outside the current implementation.
- Asynchronous payment methods are not enabled.

Historical order personal information is retained after account deletion; no automatic retention expiry is implemented. Static filenames are not content-versioned.

## Credits and Acknowledgements

- **AI assistance:** [ChatGPT](https://chatgpt.com/) supported design, fictional catalogue imagery, other visual assets and development guidance. Generated images are illustrative.
- **Responsive mockup:** Created using [Website Mockup Generator](https://websitemockupgenerator.com/) with screenshots of the deployed website.
- **Inter font:** Distributed under the SIL Open Font License 1.1; see the [font licence](static/fonts/LICENSE.txt).

## Repository Structure

The following overview lists principal application areas and documented paths, not an exhaustive filesystem inventory.

```text
kitesurf-store/
├── accounts/          # Customer accounts and profiles
├── products/          # Catalogue and product images
├── bag/               # Session-based shopping bag
├── checkout/          # Orders, Stripe and payment processing
├── config/            # Django settings and URL configuration
├── templates/         # Shared layout and page templates
├── static/            # CSS, JavaScript, fonts and images
├── assets/
│   ├── readme/        # Design and user story evidence
│   └── testing/       # Testing evidence
├── requirements.txt
├── package.json
├── pytest.ini
├── Procfile
├── README.md
└── TESTING.md
```

Local credentials, virtual environments and development archives are excluded from version control.
