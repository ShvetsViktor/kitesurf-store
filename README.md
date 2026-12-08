# KiteSurf Store — Kitesurfing Equipment E-commerce Website

**Project Status:** Feature implementation complete and deployed — final refinement, testing and documentation in progress

**Live Website:** https://kitesurf-store-0b61f643c595.herokuapp.com/

**Testing Documentation:** [TESTING.md](TESTING.md)

## Overview

KiteSurf Store is a full-stack e-commerce web application under active development for customers in the United Kingdom who want to browse and purchase kitesurfing equipment online.

The website provides a straightforward shopping experience, allowing customers to explore equipment categories, search and filter products, view detailed product information, manage a shopping bag and complete purchases securely as guests or registered customers.

Payments are simulated using Stripe Test Mode. Stripe Checkout, verified payment webhooks, transactional stock management and order confirmation emails have been implemented, tested locally and verified on Heroku.

Registered customers can view and update their profiles, manage saved delivery addresses, reuse these addresses during checkout and delete their accounts. Customer order history and order details were implemented and verified locally and on Heroku under FEAT04 on 2 December 2026.

Product catalogue and order administration use Django Admin; a separate staff dashboard is outside the initial project scope.

KiteSurf Store is an educational demonstration project that does not process real payments or fulfil physical orders. Customers are informed of the demonstration status through the shared footer, checkout page and order confirmation email.

KiteSurf Store is being developed as an original Django application for the **Gateway Qualifications Level 5 Diploma in Web Application Development — Unit 4: Full Stack Frameworks with Django (F/650/3528)**.

---

## Table of Contents

1. [Project Goals](#project-goals)
2. [Target Audience](#target-audience)
3. [User Stories and Prioritisation](#user-stories-and-prioritisation)
4. [Five Planes of UX](#five-planes-of-ux)
5. [Database Design](#database-design)
6. [Development](#development)
7. [Product Catalogue](#product-catalogue)
8. [Product Detail Page](#product-detail-page)
9. [Shopping Bag](#shopping-bag)
10. [Customer Accounts](#customer-accounts)
11. [Checkout, Stripe Payments and Orders](#checkout-stripe-payments-and-orders)
12. [Customer Order History and Order Details](#customer-order-history-and-order-details)
13. [Final Project Refinement](#final-project-refinement)
14. [AI Tools Usage](#ai-tools-usage)

Additional sections will be added as development progresses.

---

## Project Goals

### Project Purpose

KiteSurf Store is a planned full-stack e-commerce website focused on selling kitesurfing equipment to customers in the United Kingdom.

The aim of the project is to create an accessible, responsive and user-friendly online store that makes it easy for customers to find suitable equipment and complete simulated purchases online.

The project will be developed as an original Django application for Unit 4: Full Stack Frameworks with Django.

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

Authorised store staff will maintain the demonstration catalogue using Django Admin. Their needs include accurate product listings, pricing and stock information. A separate staff management dashboard is outside the initial project scope.

### Design Considerations

The needs of these user groups will guide the website's design and development.

The interface will aim to provide clear navigation, readable content, accessible controls and responsive layouts across different screen sizes.

---

## User Stories and Prioritisation

User stories define the planned functionality of KiteSurf Store from the perspective of visitors and registered customers.

The requirements are prioritised using the MoSCoW method:

- **Must Have:** Essential functionality required for the application.
- **Should Have:** Important improvements that support the user experience.
- **Could Have:** Optional features that may be implemented if time allows.
- **Won't Have:** Features excluded from the current project scope.

### Must Have

| ID | User Story |
| --- | --- |
| US01 | As a visitor, I want to browse products so that I can explore the available kitesurfing equipment. |
| US02 | As a visitor, I want to view product details so that I can make informed purchasing decisions. |
| US03 | As a customer, I want to add products to a shopping cart so that I can purchase multiple items together. |
| US04 | As a customer, I want to update quantities and remove products from my cart so that I can control my order. |
| US05 | As a customer, I want to see my order total so that I know how much I will pay. |
| US06 | As a customer, I want to complete a secure simulated online payment so that I can purchase equipment through the demonstration checkout. |
| US07 | As a customer, I want to receive confirmation of successful or unsuccessful payments so that I know the status of my purchase. |
| US08 | As a visitor, I want to register an account so that I can access customer-specific features. |
| US09 | As a registered customer, I want to log in and log out securely so that I can protect my account. |
| US10 | As a registered customer, I want to view and update my profile so that my contact information remains accurate. |
| US11 | As a registered customer, I want to view my previous orders so that I can keep track of my purchases. |
| US12 | As a registered customer, I want to add a delivery address so that I can reuse it during checkout. |
| US13 | As a registered customer, I want to view and edit my saved delivery addresses so that they remain accurate. |
| US14 | As a registered customer, I want to delete an unused delivery address so that I can manage my saved information. |
| US15 | As a registered customer, I want to delete my account securely so that I can stop using the service. |
| US16 | As a user, I want clear validation messages so that I can correct invalid information. |
| US17 | As a user, I want the website to work on different screen sizes so that I can shop using my preferred device. |
| US18 | As a visitor, I want to search for products by name so that I can find specific equipment quickly. |
| US19 | As a visitor, I want to filter products by category so that I can narrow down the catalogue. |
| US20 | As a customer, I want to see product availability so that I know whether an item can be purchased. |
| US21 | As a customer, I want my shopping cart to persist while browsing so that I do not lose selected products. |
| US24 | As a visitor, I want registration and login pages to be available only when I am logged out so that the authentication process is clear and appropriate to my current session. |
| US25 | As a customer, I want my personal information and order history to be accessible only to me so that other customers cannot view my private data. |
| US26 | As a customer, I want to complete checkout either as a guest or as a registered user so that I can choose whether to create an account before purchasing. |
| US27 | As a registered customer, I want to verify my email address so that my account can be confirmed and protected. |
| US28 | As a registered customer, I want to reset my forgotten password so that I can regain access to my account. |
| US30 | As a customer, I want to receive an order confirmation email after successful payment so that I have a record of my purchase. |

### Should Have

The initial development plan focused on essential requirements. The following enhancements were completed during final refinement.

| ID | User Story | Status |
| --- | --- | --- |
| [ENH01 (#53)](https://github.com/ShvetsViktor/kitesurf-store/issues/53) | As a customer, I want to select and enlarge different product images so that I can examine the product from multiple perspectives before making a purchase decision. | Completed — 3 December 2026 |
| [ENH02 (#54)](https://github.com/ShvetsViktor/kitesurf-store/issues/54) | As a visitor, I want to browse equipment categories directly from the homepage so that I can quickly find relevant products. | Completed — 3 December 2026 |
| [ENH03 (#55)](https://github.com/ShvetsViktor/kitesurf-store/issues/55) | As a customer, I want to browse consistently presented and responsive product cards so that I can easily compare products across different devices. | Completed — 3 December 2026 |

ENH01 extends US02, while ENH02 enhances US01 and US19. ENH03 refines US01, US02 and US17 without changing the original Must Have requirements.

### Could Have

The following originally optional user stories were deferred to the product backlog by project decision on 1 December 2026 to prioritise the Must Have requirements.

They are excluded from the current project submission scope but remain open in the GitHub product backlog as potential future enhancements. Their original acceptance criteria are retained for future development and planning traceability.

| ID | User Story |
|---|---|
| US22 | As a visitor, I want to sort products by price so that I can compare equipment within my budget. |
| US23 | As a customer, I want to see related products so that I can discover additional equipment. |
| US29 | As a visitor, I want to sign in using my Google account so that I can access the website without creating a separate password. |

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

Each user story is tracked in a GitHub Issue with acceptance criteria.

Completed user stories include catalogue, product detail, shopping bag and customer account functionality (FEAT01 and FEAT02). See the corresponding implementation sections below.

FEAT03 — Checkout, Stripe Payments and Orders has completed implementation, automated regression testing and Heroku deployment verification. Guest and registered checkout, Stripe Checkout, verified payment webhooks, transactional stock deduction, saved delivery address selection and order confirmation emails have been implemented.

FEAT03 was merged into `main` through PR #50 and verified on Heroku on 1 December 2026.

FEAT04 implements customer order history and order details (US11), including the associated ownership and privacy requirements of US25. Implementation, merge into `main` and Heroku verification are complete as of 2 December 2026.

ENH01 — Interactive Product Image Gallery (#53) was implemented, manually tested and committed to `feature/final-refinement` on 3 December 2026 as part of M5. Final regression and deployment verification are tracked under FINAL01 #52.

ENH02 — Homepage Category Navigation (#54) was implemented, manually tested and committed to `feature/final-refinement` on 3 December 2026 as part of M5. The enhancement provides responsive visual category navigation directly from the homepage and improves alignment with the original homepage wireframe. Final regression and deployment verification are tracked under FINAL01 #52.

ENH03 — Responsive Product Catalogue Card Refinement (#55) was completed and closed on 3 December 2026 as part of FINAL01 and M5. Final regression and deployment verification are tracked under FINAL01 #52.

Implementation details, automated tests and deployment verification are documented in the relevant sections of this README.

The agreed feature implementation is complete and deployed. Final assessment criteria auditing, regression testing and documentation remain.

---

## Five Planes of UX

The UX planning for KiteSurf Store follows Jesse James Garrett's Five Planes of User Experience framework.

### 1. Strategy

The purpose of KiteSurf Store is to provide an online shopping experience for customers interested in kitesurfing equipment in the United Kingdom.

The website aims to help customers find suitable equipment, understand product specifications and complete simulated purchases through a straightforward shopping process.

The main business objective is to provide an online storefront with customer-managed account details and reliable order records. Catalogue maintenance will use Django Admin.

The target audience and their needs are described in the [Target Audience](#target-audience) section.

### 2. Scope

The planned functionality is based on the requirements defined in the [User Stories and Prioritisation](#user-stories-and-prioritisation) section.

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

The sitemap shows the planned customer-facing pages and separates public navigation from authenticated account functionality. Django Admin is a separate staff-only interface.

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

Search and filtering are catalogue functions, not standalone pages. Guest checkout does not require an account. The paths are indicative and may be refined when Django URL patterns are implemented.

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

Customer profile, address and order-history pages will require authentication and ownership checks. Historical order information will be preserved independently of saved-address changes or account deletion, subject to the documented personal-data retention policy.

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

The store-page wireframes illustrate the intended layout for product discovery, product details, shopping bag, checkout, order confirmation and customer account management. The implemented interface may be simplified to meet assessment requirements and the available development time.

#### Key Interaction Decisions

- Product cards provide clear paths to product details.
- Product pages show prices, availability and an add-to-bag action.
- The shopping bag shows quantities, item totals and the overall total.
- Checkout collects necessary contact and delivery details and displays an order summary.
- Payment outcomes provide clear success or failure feedback.
- Account pages separate personal details, saved addresses and order history.

### 5. Surface

The Surface plane establishes the visual identity of KiteSurf Store. The design direction was selected during PLAN02 to create a clear, consistent and accessible shopping experience inspired by coastal environments and kitesurfing.

#### Visual Design Reference

The visual design reference illustrates the proposed homepage, product detail page, shopping bag, checkout, header, footer and reusable interface elements. It is a concept mockup rather than a screenshot of implemented functionality.

![KiteSurf Store visual design concept and style guide](assets/readme/images/kitesurf-store-visual-design.webp)

The final website will be built with Django templates, Bootstrap 5 and custom CSS. Components shown in the concept image are illustrative; only functionality defined in the prioritised user stories is in scope. In particular, reviews, newsletter subscriptions and other decorative example features are not planned requirements.

#### Colour Palette

A light **Coastal Minimal** palette was selected, using teal as the primary brand colour, complemented by slate, sky blue and neutral backgrounds.

| Role | Colour | HEX | Intended Use |
| --- | --- | --- | --- |
| Primary | Teal | `#007F86` | Primary buttons, links and brand accents |
| Secondary | Slate | `#475569` | Secondary interface details and icons |
| Accent | Sky Blue | `#38BDF8` | Limited decorative highlights |
| Background | Cool White | `#F8FAFC` | Main page backgrounds |
| Surface | White | `#FFFFFF` | Cards, forms and content panels |
| Headings | Charcoal | `#1E293B` | Headings and prominent text |
| Body Text | Dark Grey | `#334155` | Paragraphs, labels and descriptions |

White or near-white backgrounds will dominate the interface. The header will use a light background; the footer may use a darker teal treatment for visual separation. Text and interactive states will be checked for sufficient contrast during implementation and testing.

#### Typography

**Inter** is used for headings, navigation, buttons, form labels and body text. The Inter variable font is self-hosted in `static/fonts/InterVariable.woff2` rather than loaded from a third-party font CDN.

The font was integrated during PLAN06 and its delivery through Amazon S3 was verified in the browser. The SIL Open Font License 1.1 is retained in `static/fonts/LICENSE.txt`.

The planned type hierarchy is:

| Element | Planned Style |
| --- | --- |
| Main page heading (H1) | Inter Bold, approximately 48px on desktop |
| Section heading (H2) | Inter SemiBold, approximately 32px on desktop |
| Subheading (H3) | Inter SemiBold, approximately 24px on desktop |
| Body text | Inter Regular, approximately 16px |

Font sizes will scale responsively for smaller screens.

#### Branding and Logo

The KiteSurf Store logo was created with **OpenAI ChatGPT image generation** using project-specific instructions. The concept depicts a kitesurfer, kite and waves in the brand's teal colour. Two versions were generated: a horizontal logo with the **KiteSurf Store** wordmark and a standalone symbol without text.

The logos were requested with transparent backgrounds for flexible use in the header and other brand elements. They are AI-generated raster artwork, not manually constructed vector files. Any final assets will be checked for transparency, legibility at small sizes and suitability for web use before deployment.

No existing third-party logo was intentionally copied. AI-generated artwork is not guaranteed to be unique, and references to real equipment brands in the design concept do not imply affiliation or endorsement.

**Primary Logo**

<img src="assets/readme/images/logo.webp" alt="KiteSurf Store Primary Logo" width="400">

**Compact Logo**

<img src="assets/readme/images/logo-compact.webp" alt="KiteSurf Store Compact Logo" width="120">

#### Interface Components

Bootstrap 5 will provide the base for navigation, responsive grids, buttons, cards, forms and feedback messages. A small custom stylesheet will apply the selected palette, Inter typography and consistent spacing.

- **Header:** Light navigation bar with the brand logo, catalogue navigation, account access and shopping bag access.
- **Buttons:** Teal primary actions, outlined secondary actions and clearly visible hover, focus and disabled states.
- **Product cards:** Product image, name, price and availability, with clear navigation to product details.
- **Forms:** Consistent labels, inputs and validation messages.
- **Shopping bag and checkout:** Clear order totals, quantity controls and prominent checkout actions.
- **Footer:** Brand identity and relevant site navigation, without introducing features outside the agreed scope.

#### Responsive Design and Accessibility

The interface will follow a mobile-first approach using Bootstrap 5 responsive utilities and layouts. Navigation, product grids, forms and checkout content will adapt to mobile, tablet and desktop screens.

Implementation and testing will cover semantic HTML, meaningful image alternatives, keyboard navigation, visible focus indicators, associated form labels, validation feedback and adequate colour contrast. The design reference does not itself establish accessibility compliance; this will be verified against the implemented pages.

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

### Entity Relationship Diagram

![KiteSurf Store Entity Relationship Diagram](assets/readme/images/erd.webp)

### Database Relationships

- **Category → Product:** One category can contain multiple products (`PROTECT`).
- **Product → ProductImage:** One product can have multiple images (`CASCADE`). Product images will be stored in Amazon S3.
- **Product → OrderItem:** Products referenced by orders are protected from deletion (`PROTECT`).
- **User → CustomerProfile:** Each registered customer has one profile.
- **CustomerProfile → DeliveryAddress:** Customers can save multiple delivery addresses (`CASCADE`).
- **CustomerProfile → Order:** Customers can have multiple orders. Guest orders do not require an account (`SET_NULL`).
- **Order → OrderItem:** Each order contains purchased products (`CASCADE`).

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

### Catalogue Models Implementation

The catalogue database models were implemented during PLAN05 using Django ORM.

Three custom models have been defined in `products/models.py`:

- `Category`
- `Product`
- `ProductImage`

The implementation follows the Entity Relationship Diagram (ERD), with additional model-level constraints and properties to support catalogue functionality.

#### Category

The `Category` model organises products into equipment categories.

- `name` — unique category name.
- `slug` — unique URL-friendly identifier.
- `description` — optional category description.

Categories are ordered alphabetically by name.

#### Product

The `Product` model stores equipment information, pricing, stock availability and catalogue visibility.

- `category` — required foreign key to `Category`, using `PROTECT`.
- `sku` — required unique product identifier.
- `name` — product name.
- `description` — product description.
- `price` — product price in GBP.
- `stock` — available quantity, defaulting to zero.
- `is_active` — controls catalogue visibility.
- `created_at` — automatically records creation time.
- `updated_at` — automatically records modification time.

Each equipment size is represented by a separate product record with its own SKU, price and stock quantity.

Product detail pages use database IDs rather than product slugs.

The model includes:

- `primary_image` — returns the designated primary image, falls back to the first available image if no primary is designated, or returns `None` if the product has no images.
- `is_available` — returns `True` when the product is active and has stock.
- `CheckConstraint` — requires product prices to be greater than zero.

Products are ordered by creation date, newest first.

#### ProductImage

The `ProductImage` model supports multiple images for each product.

- `product` — foreign key to `Product`, using `CASCADE`.
- `image` — Django `ImageField` configured to upload to `products/`.
- `is_primary` — identifies the primary product image.

A conditional `UniqueConstraint` prevents more than one image from being marked as primary for the same product.

Product images will use Amazon S3 when the configured AWS storage backend is enabled.

#### Catalogue Data Integrity

The models implement the following rules:

- Every product must belong to a category.
- Categories containing products cannot be deleted.
- Each product must have a unique SKU.
- Product prices must be greater than zero.
- Stock quantities cannot be negative.
- Product availability is determined by stock quantity and active status.
- Out-of-stock products can remain visible in the catalogue.
- Inactive products will be excluded from the public catalogue.
- Each product can have multiple images but no more than one primary image.
- Deleting a product cascades to its related `ProductImage` database records.
- Products referenced by historical orders are protected from deletion through the `OrderItem` foreign key using `PROTECT`.

These rules are implemented through Django model fields, database constraints and model properties. Catalogue filtering and public product visibility were subsequently implemented and tested during PLAN07.

#### Implementation Status

**Status:** Completed — PLAN05 (10 November 2026).

The catalogue data layer and Django Admin functionality have been implemented and verified.

Completed work:

- Implemented `Category`, `Product` and `ProductImage` models.
- Created and applied the `products.0001_initial` migration to Neon PostgreSQL.
- Implemented database constraints for product prices, unique SKUs and primary image uniqueness.
- Configured Django Admin for category and product management.
- Implemented inline product image management.
- Added validation preventing multiple primary images per product.
- Implemented safe primary image switching.
- Verified primary image deletion.
- Added product image thumbnail previews in Django Admin.
- Integrated AWS S3 for product image uploads and storage.

**Automated testing:**

- 28 tests passed using SQLite in-memory.
- Django system checks passed with no issues.
- Database migration consistency verified.

**Manual testing:**

- Product image uploads to AWS S3 verified.
- Product image URLs verified.
- Image thumbnail previews verified in Django Admin.
- Primary image switching verified.

The primary image switching issue was documented and resolved in GitHub Issue #37.

Customer-facing catalogue views, product search and category filtering were subsequently implemented during PLAN07.

Individual product detail pages were subsequently implemented and verified during PLAN08 (17 November 2026).

## Development

### Development Environment

KiteSurf Store is being developed using Python 3.12.11 and Django 5.2.19.

The application uses a shared Neon PostgreSQL database for both local development and the deployed Heroku environment.

SQLite in-memory is configured separately for fast, isolated automated testing.

The application is deployed to Heroku, with Amazon S3 used for static files and product images.

Static file delivery, product image uploads, image previews and primary image switching have been successfully verified both locally and on Heroku.

The catalogue database models, migrations, Django Admin functionality and AWS S3 media integration were completed during PLAN05.

### Shared Layout and Design System

**Status:** Completed — PLAN06 (11 November 2026).

The shared layout and design system were implemented using Django Templates, Bootstrap 5.3.3 and custom CSS.

#### Template Structure

The application uses reusable Django templates to provide consistent navigation and styling across pages.

- `templates/base.html` — shared HTML structure, Bootstrap integration and reusable template blocks.
- `templates/includes/header.html` — responsive navigation and brand logos.
- `templates/includes/footer.html` — shared footer.
- `templates/home.html` — homepage extending the base template.
- `config/views.py` — homepage view.
- `config/urls.py` — homepage URL configuration.

The homepage is available at `/`.

#### Homepage Category Navigation — ENH02 (#54)

**Status:** Implemented and manually verified locally — 3 December 2026.

The homepage was enhanced during FINAL01 to provide direct visual navigation to equipment categories and improve alignment with the original homepage wireframe.

The implementation includes:

- Category information retrieved from the existing Django catalogue models.
- Responsive category cards displaying category names and representative images.
- Direct navigation to the product catalogue filtered by the selected category.
- Optimised WebP category images stored in `static/images/categories/`.
- Semantic links with visible keyboard focus indicators.
- Graceful handling of category image loading failures.
- Consistent use of the existing Coastal Minimal design system and Inter typography.

| Device | Layout |
| --- | --- |
| Mobile | Stacked horizontal category cards |
| Tablet | Two-column category grid with the remaining card centred |
| Desktop | Three-column category grid |

##### Implementation Files

| File | Purpose |
| --- | --- |
| `config/views.py` | Provides category data to the homepage |
| `templates/home.html` | Renders the responsive category navigation |
| `static/css/styles.css` | Provides responsive card styling and interaction states |
| `static/js/home.js` | Handles category image loading failures |
| `static/images/categories/` | Stores optimised category imagery |

The enhancement reuses the existing catalogue filtering functionality without introducing new database models or additional third-party dependencies.

##### Manual Verification — 3 December 2026

| Check | Result |
| --- | --- |
| Category card rendering | PASS |
| Navigation to the filtered product catalogue | PASS |
| Desktop layout | PASS |
| Tablet layout — iPad Mini, 768 × 1024 | PASS |
| Mobile layout — iPhone 16 Pro Max, 440 × 956 | PASS |
| Keyboard navigation and visible focus indicators | PASS |
| Category image delivery from Amazon S3 | PASS |
| Graceful handling of blocked category image requests | PASS |

Image loading failure was simulated using Chrome DevTools request blocking. The affected category retained its visible text label and navigation control without displaying a broken image.

The final implementation follows the original homepage wireframe while adapting category presentation to different screen sizes.

Final automated regression testing and Heroku deployment verification are tracked under FINAL01 #52.

#### Responsive Navigation

The header uses Bootstrap's responsive navbar component.

- Below 768px: full brand logo and collapsible navigation menu.
- From 768px: full brand logo and horizontal navigation.
- Navigation remains sticky while scrolling (`sticky-top`).
- The navigation toggle opens and closes the mobile menu.
- The brand logo links to the homepage.
- The shopping bag remains accessible when the mobile navigation is collapsed. Its item count is positioned as a badge over the shopping bag icon rather than as a separate adjacent element (FINAL01, commit `1cf47fe`).

The refinement branch uses the full logo at all viewport sizes (commit `6131f11`). During performance optimisation, the primary logo was resized and the unused compact logo was moved to the ignored `local_assets/` directory. The original branding references remain in `assets/readme/images/`. Final production verification is pending.

#### Design System

The shared stylesheet is located at `static/css/styles.css`.

Implemented styling includes:

- Coastal Minimal colour palette defined through CSS custom properties.
- Self-hosted Inter variable font.
- Responsive heading typography.
- Customised Bootstrap primary and outline-primary buttons.
- Consistent navigation and footer styling.
- Consistent keyboard focus indicators using a 3px contrasting burnt-orange outline (`#c2410c`) with a 3px offset, replacing inconsistent component-specific focus shadows.

The Inter font is stored in `static/fonts/InterVariable.woff2`.

The font is distributed under the SIL Open Font License 1.1, with the licence retained in `static/fonts/LICENSE.txt`.

#### Static Asset Delivery

Static assets are collected using Django's `collectstatic` command and uploaded to Amazon S3 when AWS storage is enabled.

The following assets have been verified:

- Custom CSS stylesheet.
- Inter variable font.
- Primary WebP logo.
- Compact WebP logo (historical verification; no longer used by the application).

The Inter font was confirmed to load successfully from Amazon S3 in the browser.

#### Favicon and Browser Branding

**Status:** Implemented and verified locally — 3 December 2026 (FINAL01).

Cross-platform favicons were generated using RealFaviconGenerator and integrated into the shared Django base template.

The favicon package is stored in `static/images/favicons/` and includes:

- `favicon.ico` — classic browser favicon.
- `favicon.svg` — scalable vector favicon.
- `favicon-96x96.png` — PNG browser favicon.
- `apple-touch-icon.png` — Apple device home screen icon.
- `site.webmanifest` — application branding metadata.
- `web-app-manifest-192x192.png` — manifest icon.
- `web-app-manifest-512x512.png` — manifest icon.

The Web App Manifest uses the KiteSurf Store name, brand theme colour (`#007f86`) and relative icon paths compatible with Amazon S3 asset delivery.

All seven files were uploaded to Amazon S3 using Django's `collectstatic` command.

| Verification | Result |
| --- | --- |
| Static file collection | PASS — 7 new files uploaded |
| ICO, SVG and manifest HTTP availability | PASS — HTTP 200 |
| Favicon formats and dimensions | PASS |
| Apple Touch icon and application title | PASS |
| Web App Manifest configuration | PASS |
| RealFaviconGenerator validation | PASS — no errors or warnings |

The favicon package provides browser and device branding without introducing Progressive Web Application (PWA) functionality.

#### Custom Error Pages

**Status:** Implemented and verified locally — 3 December 2026 (FINAL01).

Custom error templates provide consistent branding and clear customer-facing feedback when an error occurs.

- `templates/404.html` — Page Not Found.
- `templates/500.html` — Internal Server Error.

The 404 page extends the shared base template and provides navigation to the homepage and product catalogue.

The 500 page uses a standalone template to minimise dependencies on application context and database-backed navigation during server errors.

Both pages display the KiteSurf Store branding, clear error messages and navigation back to the homepage without exposing technical exception details.

| Verification | Result |
| --- | --- |
| Custom 404 page rendering with DEBUG disabled | PASS |
| Custom 500 template rendering | PASS |
| Django standard server error handler | PASS — HTTP 500 |
| Brand logo and stylesheet rendering | PASS |
| Customer-facing error messages | PASS |
| Technical exception details not displayed | PASS |

The 500 template was verified using Django's standard error handler and a locally generated HTML preview without deliberately triggering a production server failure.

Final Heroku verification will be completed following deployment of FINAL01.

#### Testing and Verification

| Check | Result |
| --- | --- |
| Django automated tests | PASS — 38 tests |
| Django system checks | PASS — 0 issues |
| Homepage rendering | PASS |
| Shared template rendering | PASS |
| Header and footer rendering | PASS |
| Responsive navigation | PASS — manual verification |
| Mobile menu toggle | PASS — manual verification |
| Brand logo display | PASS — manual verification |
| Inter font delivery from AWS S3 | PASS |
| Static file collection | PASS |

Primary and outline-primary button styles have been implemented but have not yet been visually verified on a page containing these buttons.

**Result:** The shared layout and design system are implemented and ready for use by subsequent application features.

### Technologies and Services

| Technology | Purpose |
| --- | --- |
| Python 3.12.11 | Backend programming language |
| Django 5.2.19 | Web application framework |
| django-allauth | Customer authentication, email verification and password reset |
| PostgreSQL (Neon) | Shared development and deployed application database |
| SQLite in-memory | Fast, isolated automated testing |
| pytest | Automated test runner and concise test reporting |
| pytest-django | Django integration for pytest |
| Node.js and npm | JavaScript test tooling and package management |
| Jest | JavaScript unit testing |
| jest-environment-jsdom | Browser-like DOM environment for Jest tests |
| Django Templates | Server-rendered HTML |
| Bootstrap 5 | Responsive user interface |
| JavaScript | Client-side functionality |
| AWS S3 | Static and product media file storage (verified) |
| Heroku | Application hosting (initial deployment verified) |
| Stripe Test Mode | Simulated payment processing, Stripe Checkout Sessions and verified payment webhooks |
| Stripe Python SDK | Server-side Stripe API integration and webhook signature verification |
| Gmail SMTP | Account verification, password reset and order confirmation email delivery |
| django-storages and boto3 | Django integration with Amazon S3 |
| Gunicorn | Production application server |
| [RealFaviconGenerator](https://realfavicongenerator.net/) | Cross-platform favicon generation and validation, Apple Touch icons and Web App Manifest |
| Pillow | Offline image resizing and WebP optimisation |
| FontTools 4.69.1 and Brotli 1.2.1 | Offline WOFF2 font subsetting in a separate local virtual environment |
| Chrome DevTools and Lighthouse | Browser network inspection, performance and accessibility auditing |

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

KiteSurf Store follows a test-driven development (TDD) approach where practical.

Automated tests are written using Django's built-in testing framework and can be executed using either Django's test runner or `pytest` with `pytest-django`. The `pytest` and `pytest-django` dependencies are included in `requirements.txt`.

#### Test Database

The project uses SQLite in-memory for automated testing.

This configuration provides fast, isolated test execution without modifying the Neon PostgreSQL development database.

Database migrations are applied automatically when the test database is created.

The test database selection is configured in `config/settings.py`. Both `python manage.py test` and `pytest` use SQLite in-memory by default, while normal local development continues to use Neon PostgreSQL. The `TEST_DATABASE=postgres` environment variable can be used to select the configured PostgreSQL database for tests; use only an appropriately isolated test database and never run tests against data that must be preserved.

#### pytest Configuration

The project includes a root-level `pytest.ini` file:

```ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings
python_files = tests.py test_*.py *_tests.py
addopts = --color=yes
```

- `DJANGO_SETTINGS_MODULE` selects the Django project settings.
- `python_files` defines the test module filename patterns for discovery.
- `addopts` enables coloured terminal output.
- `pytest-django` initialises Django and integrates Django's test classes with pytest.

Install all project dependencies, including `pytest` and `pytest-django`, using `pip install -r requirements.txt`.

#### Running Tests

Run the complete test suite using pytest (recommended for concise output):

```bash
pytest -q
```

Run a specific test class or method:

```bash
pytest products/tests.py -q
```

Run the complete Django test suite:

```bash
python manage.py test
```

Run product application tests:

```bash
python manage.py test products --verbosity=2
```

Check Django configuration:

```bash
python manage.py check
```

Check migration consistency:

```bash
python manage.py makemigrations --check --dry-run
```

#### JavaScript Testing (Jest)

JavaScript tests use Jest with `jest-environment-jsdom` to simulate browser DOM interactions. JavaScript dependencies are managed separately from Python dependencies through `package.json` and `package-lock.json`.

Install the JavaScript development dependencies from the project root:

```bash
npm install
```

The root-level `jest.config.cjs` configures `jsdom` and discovers test files in `tests/js/`. Django/Python tests remain in their respective applications.

Run the JavaScript test suite:

```bash
npm test
```

The JavaScript tests are located in:

- `tests/js/bag.test.js` — shopping bag interactions and interface updates.
- `tests/js/checkout.test.js` — checkout interactions, saved delivery address selection and accidental duplicate submission prevention.

The tests use Jest and jsdom. Backend validation, session handling and payment processing are tested separately in Python.

- `tests/js/checkout-success.test.js` — payment confirmation refresh behaviour.

**Latest recorded JavaScript test run (4 December 2026):** 10 tests passed across 3 suites in 0.474 seconds.

#### Historical Full Test Results — 2 December 2026

| Check | Result |
| --- | --- |
| Complete Python suite (`pytest -q`) | PASS — 258 tests, 24 subtests |
| Python test execution time | 9.94 seconds |
| Jest (`npm test`) | PASS — 7 tests, 2 suites |
| Django system checks | PASS — 0 issues |
| Git whitespace validation | PASS |
| Migration consistency | PASS — no changes detected |

#### PostgreSQL Concurrency Verification — 1 December 2026

A separate targeted test used an isolated local PostgreSQL 16 database and simulated two concurrent successful-payment webhook requests for orders competing for the final unit of a product.

| Check | Result |
| --- | --- |
| Concurrent webhook requests processed | PASS |
| One order became `PAID` | PASS |
| One order became `STOCK_ISSUE` | PASS |
| Final stock remained zero | PASS |
| Confirmation email triggered only for the completed order | PASS |

**Result:** 1 test passed in 0.45 seconds. Stripe event construction and email delivery were mocked. The temporary test was removed after verification and is not part of the permanent suite. This verifies the tested row-locking scenario, not comprehensive load testing.

#### Shopping Bag Test Results — 23 November 2026

| Check | Result |
| --- | --- |
| Complete Django test suite | PASS — 129 tests, 6 subtests |
| Django system checks | PASS — 0 issues |
| Jest shopping bag tests | PASS — 4 tests |

These results were confirmed after Header integration and shopping bag styling.

#### PLAN05 Test Results — 10 November 2026

| Test Group | Tests | Result |
| --- | ---: | --- |
| Category model | 4 | PASS |
| Product model | 8 | PASS |
| ProductImage model | 4 | PASS |
| Django Admin | 12 | PASS |
| **Total** | **28** | **PASS** |

Additional verification:

| Check | Result |
| --- | --- |
| Django system checks | PASS — 0 issues |
| SQLite in-memory test database | PASS |
| Initial catalogue migration | PASS |
| Migration consistency | PASS |
| AWS S3 product image uploads | PASS — manual verification |
| AWS S3 product media delivery on Heroku | PASS — manual verification |
| Django Admin image previews | PASS — automated and manual verification |
| Primary image switching | PASS — automated and manual verification |

**Final result:** 28 automated tests passed in 1.165 seconds.

#### TDD Regression Testing

During Django Admin development, automated tests identified two issues:

1. Selecting multiple primary images caused a database `IntegrityError`.
2. Switching the primary image could violate the database uniqueness constraint depending on inline form save order.

The issues were resolved by:

- Implementing custom inline formset validation.
- Updating the product admin formset saving logic.
- Preserving database-level uniqueness constraints.
- Adding regression tests for both primary image switching orders.

The bug was documented in GitHub Issue #37 and closed after successful regression testing.

Additional automated tests are added for new application behaviour where necessary.

#### PLAN08 Test Results — 17 November 2026

| Check | Result |
| --- | --- |
| Complete pytest suite | PASS — 81 tests, 2 subtests |
| Django system checks | PASS — 0 issues |
| SQLite in-memory test database | PASS |
| PDP functionality and image fallback regression tests | PASS |

The tests cover product detail rendering, active-product visibility, HTTP 404 handling, product information, image gallery behaviour and image fallback when no primary image is designated. The final local test run completed in approximately 1.4 seconds.

### Environment Variables and Security

Sensitive settings are managed through environment variables.

The following files and directories are excluded from version control:

- `.env`, `env.py` and other local environment files
- `.venv/`
- `__pycache__/`
- Local SQLite database files
- Generated static and media files
- `local_assets/` — original asset backups and local font optimisation tools

Django's development mode is controlled by the `DEVELOPMENT` environment variable.

The production environment does not define this variable, keeping Django debug mode disabled. Heroku release `v42` was checked on 8 December 2026 and returned `DEBUG: False`.

#### Production Security Hardening — 8 December 2026

As part of FINAL01 #52, Task 4.7 and assessment criterion P5.3, the following settings were added to `config/settings.py`:

| Setting | Value | Purpose |
| --- | --- | --- |
| `SECURE_PROXY_SSL_HEADER` | `('HTTP_X_FORWARDED_PROTO', 'https')` | Recognise HTTPS forwarded by the Heroku reverse proxy |
| `SECURE_SSL_REDIRECT` | `True` | Redirect insecure HTTP requests to HTTPS |
| `SESSION_COOKIE_SECURE` | `True` | Restrict session cookies to HTTPS |
| `CSRF_COOKIE_SECURE` | `True` | Restrict CSRF cookies to HTTPS |
| `SECURE_HSTS_SECONDS` | `3600` | Apply an initial one-hour HSTS policy |

These settings are enabled when `DEBUG` is false and the command is not detected as `manage.py test` or `pytest` by the existing command-line test detection pattern. Local development with `DEVELOPMENT=1` and the standard automated test commands retain their existing behaviour.

The proxy setting assumes that the trusted Heroku router controls the forwarded protocol header. Actual HTTPS detection and redirect behaviour must be verified after deployment. HSTS subdomain enforcement and browser preload are intentionally not enabled; the application does not require either policy. The corresponding Django warnings W005 and W021 remain visible and are not silenced.

The four original deployment warnings (W004, W008, W012 and W016) were eliminated in the local production-configuration check. The existing Python and JavaScript regression suites passed. Deployment of these changes and production HTTPS and cookie verification remain pending. See [TESTING.md](TESTING.md#django-deployment-check) for the recorded evidence.

The Git credential review on 8 December 2026 confirmed the exclusion of `.env`, `env.py` and `.venv/`. No matching confidential filenames or exposed credentials were detected in the reviewed Git history (206 commits scanned). See [TESTING.md](TESTING.md#git-credential-review--8-december-2026) for the scope and results.

### AWS S3 Configuration

Amazon S3 is configured for website static assets and uploaded product images. The configuration was adapted from the Code Institute Boutique Ado tutorial for **Django 5.2**, which uses `STORAGES` rather than the removed `STATICFILES_STORAGE` and `DEFAULT_FILE_STORAGE` settings.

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

As of 8 December 2026, `AWS_STORAGE_BUCKET_NAME` and `AWS_S3_REGION_NAME` are required environment variables when `USE_AWS` is present. The existing bucket and region are `kitesurf-store` and `eu-west-2`. The S3 domain and asset URLs are derived from the configured bucket. The new settings passed local verification; deployment of the updated code remains pending.

#### Static Asset Browser Caching — 3 December 2026

The `staticfiles` backend in `config/settings.py` now sets `object_parameters` to `{'CacheControl': 'public, max-age=86400'}`. This enables browser caching of static assets for 24 hours without applying the setting to the media backend.

An ordinary `collectstatic --noinput` run skipped 156 unchanged files. Existing objects under the S3 `static/` prefix were therefore updated using boto3 self-copy operations with `MetadataDirective="REPLACE"`, retaining existing custom metadata and common content headers. No explicit deletion was performed and the `media/` prefix was not targeted.

The logo URL subsequently returned HTTP 200 with `Cache-Control: public, max-age=86400`, unchanged ETag, content type and content length. Future static uploads use the configured cache policy. Existing filenames are not content-versioned, so returning visitors may retain older assets for up to 24 hours. Final production verification remains pending.

#### Verified Static File Delivery — 9 November 2026

| Check | Result |
| --- | --- |
| Heroku build | PASS |
| Gunicorn startup and web dyno | PASS |
| `collectstatic` | PASS — 127 static files |
| S3 `static/` files present | PASS |
| Django Admin accessible | PASS |
| Django Admin CSS displayed correctly | PASS |
| Product image upload to S3 | NOT YET TESTED |
| Product image delivery from S3 | NOT YET TESTED |

These checks confirm the initial static-file pipeline: **Django → collectstatic → Amazon S3 → browser**. They do not yet confirm product media uploads.

#### Verified Product Media Storage — 10 November 2026

| Check | Result |
| --- | --- |
| Product image upload through Django Admin | PASS |
| Product image stored in AWS S3 | PASS |
| Product image URL generated correctly | PASS |
| Product image accessible through its media URL | PASS |
| Product image thumbnail displayed in Django Admin | PASS |
| Primary image switching | PASS |
| Primary image deletion | PASS — automated test |
| Static file delivery remains operational | PASS |

These checks confirm that product images can be uploaded, stored and retrieved using the configured AWS S3 media backend.

The implementation supports multiple images per product while enforcing a maximum of one primary image.

### Deployment

KiteSurf Store is deployed to Heroku.

**Live Application:** https://kitesurf-store-0b61f643c595.herokuapp.com/

**Hosting Platform:** Heroku  
**Application Server:** Gunicorn  
**Static and Media Storage:** Amazon S3  
**Initial Deployment:** 9 November 2026

The initial deployment was completed successfully. Heroku build logs confirmed that Django collected and uploaded 127 static files to Amazon S3.

Application logs confirmed that Gunicorn started successfully and the web dyno entered the `up` state.

The Django Admin interface was verified to load correctly, including CSS assets served from Amazon S3.

The customer-facing homepage has been implemented and verified locally during PLAN06. The shared layout includes responsive navigation, brand logos and a footer.

The homepage and shared layout have been deployed and verified on Heroku.

The catalogue models, Django Admin and AWS S3 product media integration have been implemented and tested successfully in both local development and the deployed Heroku environment.

Product image uploads, image previews and primary image switching were manually verified through Django Admin.

The customer-facing product catalogue, including product search and category filtering, was implemented, tested and deployed during PLAN07.

The catalogue was manually verified on Heroku on 12 November 2026. Product listings, images, fallback images, stock availability, search, category filtering and combined filtering work as expected.

Individual product detail pages were implemented and deployed during PLAN08. The session-based shopping bag, Header integration and responsive styling were completed in Issue #44, merged through PR #45 and verified on Heroku on 23 November 2026. Customer accounts were subsequently completed in FEAT02. FEAT03 checkout, Stripe payment processing, transactional stock management and order confirmation emails were implemented, tested and verified on Heroku on 1 December 2026.

#### Heroku Deployment Guide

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

Do not define `DEVELOPMENT` on Heroku. To disable S3 in a local environment, remove `USE_AWS` rather than setting it to `False`. Never commit credentials or publish Config Var values. See [Environment Variables and Security](#environment-variables-and-security).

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

#### Production Release Verification

Heroku release `v42`, deployed on 4 December 2026 at 00:51 UTC, was verified against the corresponding Git commit on the `main` branch following the merge of PR #60.

The deployed commit `962c7670` matched the verified repository commit, and the local working tree was clean.

Detailed release verification evidence is documented in [TESTING.md](TESTING.md#production-release-verification).

On 8 December 2026, adding the two AWS configuration variables created Heroku release `v43` and restarted the application. This was a configuration-only release, not a deployment of the updated source code.

#### Customer Order History Deployment — 2 December 2026

- FEAT04 was merged into `main` and verified on Heroku.
- Order history, order details and access restrictions passed manual verification.
- Final local regression checks: 258 Python tests, 24 subtests, 7 Jest tests, no Django system check issues and no migration changes.

#### Customer Accounts Deployment — 25 November 2026

- FEAT02 was merged into `main` (merge commit `2360797`) and deployed to Heroku.
- Registration, login, email verification, password reset, profile management, delivery address CRUD and account deletion were manually verified.
- Final local checks: 174 Django tests passed, 6 subtests passed and Django system checks reported 0 issues.
- At the time of FEAT02 deployment, email messages used Django's console backend. SMTP delivery was subsequently implemented and verified locally during FEAT03.

#### Shopping Bag Deployment — 23 November 2026

- PR #45 was merged into `main` (merge commit `9a371cc`), closing Issue #44.
- Shopping Bag functionality, Header item counter and responsive styling were manually verified on Heroku.
- Final local checks: 129 Django tests passed, 6 subtests passed, 4 Jest tests passed and Django system checks reported 0 issues.

#### Product Detail Page Deployment — 17 November 2026

- Feature branch `feature/product-detail` merged into `main` through a Pull Request.
- Heroku release **v21** deployed successfully from commit `bbfe6957`.
- Build succeeded and Gunicorn workers started successfully.
- Production manual functional checks passed, including product detail pages, image gallery and fallback handling, stock information, navigation and expected HTTP 404 responses.
- Product images were visually verified to load from AWS S3.
- Reviewed Heroku logs showed successful HTTP 200 responses for the catalogue and PDP and expected HTTP 404 responses for invalid or unavailable product URLs; no HTTP 500 responses were observed in the supplied log excerpt.
- Requests for `/favicon.ico` returned HTTP 404; favicon setup remains a separate minor improvement and does not affect PDP functionality.

---

## Product Catalogue

**Status:** Completed and deployed — PLAN07 (12 November 2026).

The customer-facing product catalogue is available at `/products/`.

The catalogue allows visitors to browse kitesurfing equipment, search products by name, filter products by category and check product availability.

### Implementation

The catalogue uses the existing `Category`, `Product` and `ProductImage` Django models.

The product list view is implemented in `products/views.py`.

The interface is implemented in `products/templates/products/product_list.html` and extends the shared `base.html` template.

### Product Visibility

The catalogue displays active products only.

- Active products with stock are displayed as `In stock`.
- Active products without stock remain visible as `Out of stock`.
- Inactive products are excluded from the public catalogue.

Product availability is determined using the existing `Product.is_available` property.

### Search and Category Filtering

Visitors can search for products by name using a GET request.

The search uses Django ORM's `icontains` lookup to perform case-insensitive matching.

Category filtering uses the category slug.

Both filters can be applied simultaneously.

The catalogue uses the following query parameters:

| Parameter | Purpose | Example |
| --- | --- | --- |
| `q` | Search by product name | `?q=kite` |
| `category` | Filter by category slug | `?category=boards` |
| `q` and `category` | Combine search and filtering | `?q=surf&category=boards` |

Search input is stripped of leading and trailing whitespace.

The selected category and search query remain populated after form submission.

Invalid category slugs return an empty product list rather than causing a server error.

### Product Cards

Each product card displays:

- Primary product image.
- Product name.
- Price in GBP.
- Stock availability badge.

If a product has no images, the catalogue displays the fallback image:

`static/images/default-image-fallback.webp`

Product images are retrieved through the configured Django storage backend, using Amazon S3 when AWS storage is enabled.

The interface uses Bootstrap's responsive grid and card components.

### Responsive Product Catalogue Card Refinement — ENH03 (#55)

**Status:** Completed — 3 December 2026 (FINAL01).

The catalogue was refined following comparison with the original wireframes. The implementation uses consistent square image containers and `object-fit: contain` to preserve image proportions without cropping or distortion. Product information is arranged consistently within each grid row, and the entire product card is a semantic navigation link to its detail page.

| Device | Layout |
| --- | --- |
| Mobile | Single-column vertical product cards |
| Tablet | Two-column product grid |
| Desktop | Three-column product grid |

Horizontal mobile cards were initially considered, but vertical cards were retained following visual review of the implemented mobile interface. This is an intentional refinement of the original wireframe rather than a change to catalogue functionality.

The changes are implemented in `products/templates/products/product_list.html` and `static/css/styles.css`. Existing fallback images, availability badges, search and category filtering are retained. The cards use the shared contrasting keyboard focus indicator. No new models, migrations or dependencies are required.

The existing product-card navigation test required adjustment because its literal HTML assertion depended on the opening anchor tag being written on one line. The rendered link still pointed to the correct product detail page. Final automated regression testing and Heroku verification are consolidated under FINAL01 #52.

### Empty States

The catalogue displays appropriate feedback when no products are available.

- `No products available.` — the catalogue contains no active products.
- `No products match your search or filters.` — search or filtering produces no matching products.

### Automated Testing

Automated tests use Django's built-in testing framework and SQLite in-memory.

The catalogue tests cover:

- Catalogue URL and HTTP response.
- Template rendering.
- Active and inactive product visibility.
- Out-of-stock product visibility.
- Case-insensitive product search.
- Category filtering.
- Combined search and category filtering.
- Invalid category handling.
- Empty catalogue and no-results states.
- Product names and prices.
- Stock availability labels.

#### Test Results — 12 November 2026

| Check | Result |
| --- | --- |
| Complete Django test suite | PASS — 63 tests |
| Django system checks | PASS — 0 issues |
| SQLite in-memory test database | PASS |

The complete test suite was executed using:

`python manage.py test`

### Manual Functional Testing

Manual testing was performed locally in the browser.

| Test | Result |
| --- | --- |
| Product names and prices | PASS |
| In-stock and out-of-stock labels | PASS |
| Inactive product exclusion | PASS |
| Product images and fallback image | PASS |
| Full product name search | PASS |
| Partial and case-insensitive search | PASS |
| Category filtering | PASS |
| Combined search and filtering | PASS |
| Empty search results | PASS |
| Resetting search and filters | PASS |
| Search whitespace handling | PASS |
| Search and category selection persistence | PASS |

### Accessibility Review

The catalogue template was reviewed for semantic HTML and accessible form controls.

| Check | Result |
| --- | --- |
| Search input has an associated label | PASS |
| Category filter has an associated label | PASS |
| Product images have alternative text | PASS |
| Semantic HTML structure | PASS — code inspection |

The search form uses `role="search"`.

Form labels use Bootstrap's `visually-hidden` class to remain accessible to assistive technologies.

### Known Limitations

- Product detail pages are now implemented (PLAN08).
- Product cards now link to their corresponding product detail pages.
- Session-based shopping bag functionality, Header integration and responsive styling were completed in Issue #44 and verified on Heroku on 23 November 2026. Checkout integration was implemented and verified on Heroku under FEAT03.
- Price sorting and related products are outside the final scope.

### Deployment Status

**Status:** Deployed and verified — 12 November 2026.

The product catalogue was merged into `main` and successfully deployed to Heroku.

**Live Catalogue:** https://kitesurf-store-0b61f643c595.herokuapp.com/products/

#### Production Verification

Manual functional testing was performed on the deployed Heroku application.

| Check | Result |
| --- | --- |
| Catalogue page loads successfully | PASS |
| Product names and prices display correctly | PASS |
| In-stock and out-of-stock labels | PASS |
| Inactive products are excluded | PASS |
| Product images load from AWS S3 | PASS |
| Fallback images display correctly | PASS |
| Product name search | PASS |
| Case-insensitive and partial search | PASS |
| Category filtering | PASS |
| Combined search and category filtering | PASS |
| Empty search results | PASS |
| Search and filter values persist | PASS |

**Result:** The deployed catalogue behaves as expected and matches the locally tested implementation.

PLAN07 is complete.

---

## Product Detail Page

**Status:** Original implementation completed and deployed — PLAN08 / GitHub Issue #41 (17 November 2026). Interactive gallery enhancement ENH01 (#53) completed and manually verified locally on 3 December 2026; final deployment verification is pending.

Individual product pages are available at `/products/<int:pk>/`. Visitors can open a product detail page from the catalogue and return using the **Back to Products** link.

### Implementation

- `products/urls.py` defines the `product_detail` route using a product's database ID.
- `products/views.py` implements `product_detail(request, pk)` using `get_object_or_404` and prefetches related product images.
- `products/templates/products/product_detail.html` extends the shared base template and displays product details and an image gallery.
- Only active products are accessible through the public PDP; inactive and nonexistent products return HTTP 404.

### Product Information and Availability

The page displays the product's category, name, description, price in GBP and stock availability. Active products with zero stock display **Out of Stock**; products with available stock display **In Stock**.

### Product Image Gallery and Fallback

- A designated primary image is displayed as the main product image.
- When multiple images exist, all images, including the primary image, are displayed as selectable thumbnails. Single-image products do not display thumbnails.
- If images exist but none is designated primary, the first available image is used as the main image.
- If the product has no images, the default placeholder image is displayed.
- Product media URLs use the configured storage backend; AWS S3 image delivery was manually verified in production.

The `Product.primary_image` property implements the image selection fallback.

#### Product Image Fallback Bug (#42)

**Status:** Fixed and closed.

[GitHub Issue #42 — PDP displays placeholder when product images have no primary image](https://github.com/ShvetsViktor/kitesurf-store/issues/42)

During PLAN08, a defect was identified where the Product Detail Page displayed the fallback placeholder even when product images were available but none was designated as the primary image.

The defect was resolved using TDD by updating the `Product.primary_image` property and the PDP gallery rendering logic.

The fix ensured that:

- An explicitly designated primary image takes priority.
- The first available product image is displayed when no primary image is designated.
- The fallback placeholder is displayed only when no product images exist.

Automated regression tests were added, and the existing Django Admin test was updated to reflect the corrected fallback behaviour.

Manual verification covered:

- A single image without a primary flag.
- Multiple images without a primary flag.
- Multiple images with an explicitly designated primary image.
- A product without images.

**Verification:** PASS — 81 automated tests and 2 subtests passed.

#### Interactive Product Image Gallery — ENH01 (#53)

Implemented during FINAL01 on 3 December 2026. Semantic thumbnail buttons in `products/templates/products/product_detail.html` use accessible labels and `aria-pressed`. Vanilla JavaScript in `static/js/product-gallery.js` updates the main image from `data-image-url` without reloading the page and synchronises the selected thumbnail state.

Gallery styles in `static/css/styles.css` provide a teal selected border, responsive thumbnail wrapping and a square main image area capped at 450px. `object-fit: contain` preserves image proportions and prevents layout shifts when switching between images of different aspect ratios. Existing keyboard focus indicators are retained. No backend changes, migrations or additional dependencies were required.

| Manual verification — 3 December 2026 | Result |
| --- | --- |
| Primary image, thumbnail switching and return to primary image | PASS |
| Selected thumbnail feedback and keyboard interaction | PASS |
| Single-image and missing-image fallback behaviour | PASS |
| Mobile and desktop gallery interaction | PASS |
| Layout stability and image proportions | PASS |

Full-screen viewing, magnification, carousels and swipe gestures are outside scope. Final automated regression and Heroku verification are tracked under FINAL01 #52.

### Automated Testing

The original PDP and image fallback behaviour were developed and verified using TDD and regression tests during PLAN08. Original coverage includes:

- Successful rendering of active products.
- HTTP 404 responses for nonexistent and inactive products.
- Product information and stock availability.
- Main image and additional image rendering.
- Fallback to the first image when no primary is designated.
- Placeholder rendering when no images exist.
- Prevention of duplicated main images in the original static thumbnail gallery (superseded by ENH01, which intentionally includes the primary image among selectable thumbnails).

**Final local verification (17 November 2026):** `pytest -q` — **81 passed, 2 subtests passed**; `python manage.py check` — **0 issues**.

### Manual and Production Verification

All ten planned local PDP manual scenarios passed. After the feature branch was merged into `main`, the deployed Heroku application was manually tested again, including navigation, product details, availability, image loading, fallback behaviour and expected 404 responses.

| Check | Result |
| --- | --- |
| Production deployment — Heroku release v21 (`bbfe6957`) | PASS |
| PDP routes and catalogue navigation | PASS |
| Product information and availability | PASS |
| Main image, thumbnails and image fallback | PASS |
| AWS S3 product image delivery | PASS |
| Inactive and nonexistent product handling | PASS |
| Heroku logs — no HTTP 500 errors observed | PASS |

**Result:** PLAN08 / Issue #41 completed, merged, deployed and verified on 17 November 2026.

---

## Shopping Bag

**Status:** Completed and deployed — FEAT01 / GitHub Issue #44 (23 November 2026).

The session-based shopping bag, Header integration and responsive styling are complete. PR #45 was merged into `main` (commit `9a371cc`), and the feature was manually verified on Heroku on 23 November 2026.

### Implementation

The dedicated `bag` Django application stores selected product IDs and quantities in Django Sessions. Anonymous visitors can use the shopping bag without signing in. No separate shopping bag database model is required.

An example session structure is:

```python
{
    "1": 2,
    "5": 1
}
```

The application retrieves product information from the existing `Product` model and calculates item subtotals and the overall total using Python `Decimal`.

### Shopping Bag Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/bag/` | Display shopping bag contents and totals |
| POST | `/bag/add/<product_id>/` | Add a product (JSON response) |
| POST | `/bag/update/<product_id>/` | Update quantity (JSON response) |
| POST | `/bag/remove/<product_id>/` | Remove a product (JSON response) |

Add, update and remove operations accept POST requests and return JSON responses. Server-side validation rejects invalid product IDs, unavailable products, malformed or non-positive quantities and quantities exceeding stock. Invalid requests do not overwrite valid quantities already stored in the session.

### Customer Interface and JavaScript

The final refinement branch includes a compact responsive item grid, directional navigation actions and explicit free UK delivery messaging. See [Final Project Refinement](#final-project-refinement) for the latest implementation status.

- Product Detail Pages provide an Add to Bag form for available products.
- The Shopping Bag page displays selected product images, names, prices, quantities, item subtotals and the overall total.
- Customers can update quantities or remove products.
- An empty-bag message appears when no products remain.
- A Continue Shopping link returns customers to the catalogue.
- `static/js/bag.js` uses the Fetch API to submit Add, Update and Remove requests without reloading the page.
- The script updates item subtotals and totals, removes deleted items from the DOM and displays success or error feedback.
- The responsive Header displays a shopping bag icon with an overlaid item-count badge, updated asynchronously after bag operations. The badge positioning was refined during FINAL01.
- The bag page uses responsive product cards, an order summary and a styled empty-bag state.

### Automated Testing

Django tests cover session persistence, product availability, quantity validation, JSON responses, totals, HTTP methods and page rendering. JavaScript tests use Jest and jsdom, with mocked Fetch API responses.

**Latest confirmed results:**

| Check | Result |
| --- | --- |
| Django automated tests | PASS — 129 tests, 6 subtests |
| Django system checks | PASS — 0 issues |
| Jest tests (`tests/js/bag.test.js`) | PASS — 4 tests |

The four Jest tests cover Header item-count updates, subtotal and total updates, product removal and the empty-bag message after removing the final product. Backend error handling and session validation are covered by Django tests; key user journeys have also been manually verified locally.

### Completion and Deployment

- [x] Add a shopping bag icon/link and item counter to the shared Header.
- [x] Make the item count available to shared templates and update it asynchronously after bag operations.
- [x] Complete shopping bag page styling using the existing Coastal Minimal design system.
- [x] Verify the finished Header and shopping bag interface manually.
- [x] Rerun the full Django and Jest test suites and Django system checks.
- [x] Merge PR #45 into `main` and verify the deployed feature on Heroku.

**Result:** Issue #44 is closed. Shopping Bag is completed, merged and deployed. Checkout, payment processing and order creation were implemented and verified on Heroku under FEAT03.

---

## Customer Accounts

**Status:** Completed and deployed — FEAT02 (25 November 2026).

The `accounts` Django application provides registration, login, logout, mandatory email verification and password reset using `django-allauth`. Authenticated customers can view and update their profile, manage saved UK delivery addresses and delete their account after password confirmation.

### Customer Profiles and Addresses

- `CustomerProfile` is linked to Django's User model through a `OneToOneField` and created automatically using a `post_save` signal.
- Customers can update their first and last names; their email is displayed as read-only profile information.
- `DeliveryAddress` is linked to `CustomerProfile` through a `ForeignKey` and supports customer-facing create, read, update and delete operations.
- Address forms validate UK postcodes server-side. Customers can save multiple addresses and select one default address.
- Authentication and ownership checks prevent customers from accessing or changing another customer's addresses.
- Account deletion requires password confirmation and removes the associated profile and saved addresses.

### Personal Data Retention

Customers can permanently delete their accounts through the account deletion page. Account deletion requires authentication, explicit confirmation and verification of the customer's current password.

#### Deleted Data

When a customer deletes their account, the following records are removed:

- Django user account, including authentication credentials and personal profile information.
- Associated CustomerProfile record.
- All saved DeliveryAddress records associated with the customer profile.

The customer is logged out as part of the account deletion process.

#### Retained Order Data

Historical order records are retained independently of customer accounts to preserve transaction history, order integrity and payment reconciliation information.

Retained order information includes:

- Order reference and timestamps.
- Customer name, email address and telephone number, where provided.
- Delivery address recorded at checkout.
- Product names, quantities and purchase prices.
- Order totals and delivery costs.
- Order and payment status.
- Stripe payment and checkout session references, where available.

The relationship between Order and CustomerProfile uses a nullable foreign key with `on_delete=models.SET_NULL`.

When the customer profile is deleted, the associated orders remain intact, but their customer relationship is set to NULL.

Historical orders are not automatically associated with newly registered accounts using the same email address.

#### Retention Scope

Account deletion removes account-related records but does not anonymise or erase personal information stored within historical orders.

KiteSurf Store is an educational demonstration project operating with Stripe Test Mode. Historical order information is retained to demonstrate order management, transaction integrity and payment reconciliation.

The current implementation does not automatically expire historical order records after a defined retention period. A production deployment would require an appropriate retention schedule and a review of applicable data protection obligations.

### Email Configuration

Email verification and password reset links are generated through `django-allauth`. The original FEAT02 deployment used Django's console email backend. Gmail SMTP delivery was subsequently implemented during FEAT03. Verification email delivery, password reset email delivery and successful password recovery were verified locally on 1 December 2026. Automated tests use the in-memory email backend. SMTP was also configured and verified on Heroku on 1 December 2026.

### Testing and Deployment

| Check | Result |
| --- | --- |
| Complete Django test suite (25 November 2026) | PASS — 174 tests, 6 subtests |
| Django system checks | PASS — 0 issues |
| Manual account functionality verification on Heroku | PASS |

FEAT02 was merged into `main` (merge commit `2360797`) and deployed to Heroku on 25 November 2026. The GitHub issue is closed.

Checkout and order creation were implemented and verified on Heroku under FEAT03. Registered customers can reuse saved delivery addresses during checkout. Customer order history, order details and associated ownership checks were implemented and verified locally and on Heroku under FEAT04.

---

## Checkout, Stripe Payments and Orders

**Status:** Completed — FEAT03, deployed and verified on Heroku (1 December 2026).

### Implementation

The dedicated `checkout` Django application provides guest and registered checkout, validated delivery information, order creation, Stripe payment processing and order confirmation emails. It integrates Stripe Checkout in Test Mode with the session-based shopping bag, product catalogue and customer accounts.

### Order Models

The `Order` and `OrderItem` models are implemented in `checkout/models.py`. Orders store a unique reference, an optional relationship to `CustomerProfile`, contact and UK delivery information, subtotal, delivery cost, final total, Stripe Checkout Session and payment reference fields, status and timestamps.

Order items preserve product names, quantities and unit prices independently of future catalogue changes. Guest orders do not require an account. Orders and order items are accessible through Django Admin.

### Checkout Forms and Customer Information

The checkout ModelForm validates customer contact and UK delivery information server-side. Registered customers benefit from email prefilling, default delivery address prefilling and selection of alternative saved addresses. Delivery information remains editable before payment.

JavaScript updates delivery fields immediately when a saved address is selected. A server-side selection mechanism remains available without JavaScript. Address selection is restricted to the authenticated customer's own addresses.

### Shopping Bag and Order Totals

Selected product IDs and quantities are retrieved from Django Sessions. Current prices are retrieved from the database rather than trusted from client-side input. Item subtotals and order totals use Python `Decimal`. UK delivery is free (£0.00).

The checkout displays products, quantities, subtotals and the final total. Empty bags, missing or inactive products, invalid quantities and quantities exceeding stock cannot proceed to payment. Unavailable items can be removed from the bag. The Product Detail Page disables adding further units when the bag reaches the available stock limit.

### Stripe Checkout Integration

A pending local order and its items are created before establishing a Stripe Checkout Session. Validated product names, quantities and prices are sent to Stripe, and the session identifier is stored against the order.

Customers are redirected to Stripe's hosted checkout interface. Card details are handled by Stripe, not stored by KiteSurf Store. Stripe Test Mode is used, with card payments enabled in the configured demonstration environment.

Stripe API errors receive customer-facing feedback. If creation of a new session fails, the associated incomplete local order is removed and the shopping bag and submitted checkout details are preserved.

### Checkout Session Reuse

The application tracks the active checkout order in the customer's Django session.

- Matching open Stripe Checkout Sessions are reused when contact details, delivery information, products, quantities and prices remain unchanged.
- When checkout information changes, the previous open session is expired before a replacement is created.
- If Stripe reports that a previous session has expired, its pending order is marked `EXPIRED` and a new checkout can be created.
- Previously completed payments are directed to the payment confirmation flow rather than immediately creating another payment attempt.

JavaScript disables the payment button after submission to prevent accidental repeated submissions and restores it when the customer returns using browser navigation.

### Stock and Payment Confirmation

Stock is validated before checkout but is not reserved while a Stripe Checkout Session is open.

The webhook verifies the signature of `checkout.session.completed` events, checks payment status, matches the Stripe session to the local order, and validates GBP currency and the paid amount against the stored order total.

Within a database transaction, row-level locking (`select_for_update()`) and aggregation of repeated product quantities ensure all-or-nothing stock deduction. If sufficient stock exists, the order becomes `PAID`. Otherwise, it becomes `STOCK_ISSUE` and no stock is deducted for that order.

Duplicate webhook deliveries do not repeat stock deductions or confirmation email processing. Browser redirects cannot independently mark orders as paid.

Concurrent customers may reach Stripe Checkout for the final unit because stock is not reserved before payment. Transactional stock management prevents negative stock and partial deductions. `STOCK_ISSUE` orders require administrative review.

### Payment Feedback

Dedicated success and cancellation pages provide customer feedback. The confirmation page checks the associated local order and displays confirmed payment information only after the order becomes `PAID`. Pending confirmation receives separate feedback and a limited number of automatic page refreshes.

The shopping bag is cleared after verified successful payment when its contents match the purchased items. Returning from Stripe without paying does not confirm an order or deduct stock. Declined card payments receive feedback through Stripe Checkout.

### Cancellation and Expiration Scope

BUG03 (#58) was resolved on 3 December 2026: returning to checkout restores previously submitted contact and delivery details from the session-associated order, while preserving explicit saved-address selection and allowing edits. Guest and registered recovery were manually verified according to the closed issue. Final regression and deployment verification remain pending.

Customers returning without completing payment receive cancellation feedback and retain their shopping bag. The browser return does not independently change the local order status.

Matching open sessions can be reused. Outdated or expired sessions are handled during subsequent checkout attempts. Automatic processing of `checkout.session.expired` webhook events is outside scope, so abandoned unpaid orders may remain `PENDING` until a subsequent attempt or administrative review. Pending orders do not reserve stock, so no stock release is required.

Asynchronous payment methods are outside scope; the configured demonstration checkout uses cards only.

### Order Confirmation Emails

Confirmation emails are triggered using Django's `transaction.on_commit()` after verified payment and successful stock deduction. They are sent to the submitted checkout email address for guest and registered orders.

Emails include the customer name, unique order reference, products, quantities, unit prices, subtotal, delivery cost, final GBP total, delivery address and a short demonstration-order notice.

Duplicate webhook processing does not trigger another confirmation email. Delivery failures are logged without reversing the completed payment or stock transaction. Gmail SMTP delivery has been verified locally and on Heroku.

### Demonstration Store Notices

Short notices in the shared footer, checkout page and order confirmation email explain that no real payments or physical fulfilment take place. These notices preserve the professional storefront design while making the demonstration environment clear.

### Automated Testing

The automated suite covers order models, historical order information, checkout validation, guest and registered checkout, saved address selection and ownership, product availability, quantity validation, server-side totals, Stripe Session creation, Stripe API errors, session reuse and expiration, webhook signature and payment validation, transactional stock deduction, insufficient stock, duplicate webhook processing, payment feedback, shopping bag clearing, email generation and JavaScript checkout interactions.

#### Final Local Test Results — 1 December 2026

| Check | Result |
| --- | --- |
| Complete Python suite | PASS — 246 tests, 24 subtests |
| Jest | PASS — 7 tests, 2 suites |
| Django system checks | PASS — 0 issues |
| Git whitespace validation | PASS |
| Separate PostgreSQL concurrency verification | PASS — 1 targeted test |

The temporary PostgreSQL concurrency test is not part of the permanent suite. See the Development section for its scope and results.

### Manual Functional Testing

The following scenarios were verified during local development.

| Scenario | Result |
| --- | --- |
| Guest and registered checkout | PASS |
| Default and alternative saved delivery address selection | PASS |
| Immediate delivery field updates | PASS |
| Stripe Test Mode payment and verified webhook | PASS |
| Successful order status update and stock deduction | PASS |
| Insufficient stock after payment | PASS |
| Stripe Checkout cancellation and retained bag | PASS |
| Declined card payment | PASS |
| Stock unchanged and bag retained after declined payment | PASS |
| No confirmation email after declined payment | PASS |
| Repeated unchanged checkout reuses existing order | PASS |
| Changed delivery details create replacement checkout | PASS |
| Changed quantities create replacement checkout | PASS |
| Shopping bag cleared after confirmed payment | PASS |
| Payment confirmation page refresh | PASS |
| Subsequent purchase creates a new order | PASS |
| Order confirmation email delivery, reference and details | PASS |
| Account verification email delivery | PASS |
| Password reset email delivery and password recovery | PASS |
| Order records accessible through Django Admin | PASS |

### Known Limitations and Future Improvements

- Pending orders do not reserve stock before payment.
- Abandoned checkout sessions are not automatically expired in the local database through webhook events.
- Session reuse reduces repeated order creation but does not provide comprehensive protection against simultaneous checkout submissions.
- Dedicated checkout rate limiting is outside the current implementation.
- Asynchronous payment methods are not enabled.

### Deployment Status

FEAT03 was merged into `main` through PR #50, deployed to Heroku and verified on 1 December 2026.

| Deployment verification | Result |
| --- | --- |
| Guest and registered checkout, saved address selection and totals | PASS |
| Stripe Test Mode payment, webhook and order status | PASS |
| Stock deduction and shopping bag clearing | PASS |
| Declined payment, cancellation and shopping bag retention | PASS |
| Checkout Session reuse and replacement | PASS |
| Order confirmation email delivery | PASS |
| Account verification and password reset via HTTPS links | PASS |
| Responsive layouts and customer-facing feedback | PASS |
| Logout repeat verification | PASS |

The reviewed Heroku logs contained four successful Stripe webhook responses (HTTP 200) and no HTTP 500 responses. Two logout requests returned HTTP 403; logout passed on repeat manual verification. The cause of the earlier responses was not established. Requests for `/favicon.ico` returned HTTP 404; favicon setup remains a minor visual refinement.

**FEAT03 is complete.** Customer order history and order details have subsequently been implemented under FEAT04.

---

## Customer Order History and Order Details

**Status:** Completed and deployed — FEAT04 (2 December 2026).

### Implementation

The existing `accounts` application provides read-only order history and order detail pages using the existing `Order`, `OrderItem` and `CustomerProfile` models. No new models or migrations are required.

- Order history displays the customer's own orders in reverse chronological order, including reference, date, status and final total.
- Each order links to its detail page using its unique order reference.
- Order details display stored product names, quantities, historical unit prices, subtotal, delivery cost, final total, contact details and delivery address.
- Historical information is read from the order records rather than current product prices or saved addresses.
- Customers access Order History from My Profile and can navigate back from order details.
- Customers without orders receive an empty-history message and navigation to the catalogue or profile.
- The templates extend the shared layout and use Bootstrap responsive tables and layouts, semantic headings and accessible link labels.

### Authentication and Ownership

Both pages require authentication. Order queries are restricted to the authenticated customer's profile. Another customer's order and nonexistent orders return HTTP 404. Guest orders are not accessible through customer account pages and are not associated with accounts by matching email addresses. Customers cannot edit or delete orders through these pages.

### Automated Testing — 2 December 2026

The 12 tests in `accounts/test_orders.py` cover authentication, ownership, reverse chronological ordering, empty history, profile navigation, owned order details, cross-account restrictions, guest order privacy, nonexistent orders, historical product information and order detail navigation.

| Check | Result |
| --- | --- |
| FEAT04 tests | PASS — 12 tests |
| Complete Python suite | PASS — 258 tests, 24 subtests |
| Jest | PASS — 7 tests, 2 suites |
| Django system checks | PASS — 0 issues |
| Migration consistency | PASS — no changes detected |
| Git whitespace validation | PASS |

### Manual Functional Testing

All planned local manual functional checks were reported as passed on 2 December 2026.

| Scenario | Result |
| --- | --- |
| Registered Stripe Test Mode purchase appears in order history | PASS |
| Order reference, date, status and total | PASS |
| Order details, products, quantities, prices and delivery information | PASS |
| Multiple orders and empty history | PASS |
| Anonymous and cross-account access restrictions | PASS |
| Guest order privacy | PASS |
| Responsive layouts and navigation | PASS |
| Heroku verification | PASS |

### Deployment Status

The feature branch `feature/customer-order-history` was merged into `main` and the feature was verified on Heroku on 2 December 2026.

#### Production Verification

| Check | Result |
| --- | --- |
| Customer order history and own order details | PASS |
| Cross-account order access returns HTTP 404 | PASS |
| Nonexistent order returns HTTP 404 | PASS |
| Anonymous access redirects to login | PASS |
| Order information, totals and delivery details | PASS |
| Empty history, responsive layouts and navigation | PASS |
| Reviewed Heroku logs — no HTTP 500 responses observed | PASS |

Expected HTTP 404 responses were observed during access-control checks. Custom error page styling remains part of final refinement.

The final local regression run on `main` confirmed 258 Python tests and 24 subtests passed in 9.94 seconds, 7 Jest tests passed across 2 suites in 0.454 seconds, no Django system check issues, no migration changes and no Git whitespace errors. The working tree was clean and `main` was up to date with `origin/main`.

**Result:** FEAT04 is complete. All agreed feature development is complete; final refinement, comprehensive testing, documentation and assessment auditing remain.

---

## Final Project Refinement

**Status:** In progress — FINAL01 #52, M5 (3 December 2026).

| Metric | Status |
| --- | ---: |
| Total GitHub Issues | 52 |
| Closed Issues | 46 |
| Open Issues | 6 |
| Completed Must Have User Stories | 26/27 (96.3%) |
| Deferred Could Have User Stories | 3 |
| Completed enhancement Issues | 3 |
| Closed milestones | 4/5 |

US17 (#17), QA01 (#29) and FINAL01 (#52) remain in scope. US22, US23 and US29 remain open in the deferred backlog. The original wireframes and acceptance criteria are preserved.

### Shared Interface and Customer Journey

- Sticky navigation keeps the Shopping Bag accessible outside the collapsed mobile menu. The item counter is an overlapping badge.
- Bootstrap Toast notifications integrate Django Messages and asynchronous Shopping Bag feedback, with dismissal controls and a direct Shopping Bag link after successful additions. Inline validation feedback is retained.
- Authentication forms and profile/address navigation use consistent styling and clearer validation feedback.
- Mobile product gallery spacing was reduced after ENH01.
- Shopping Bag items use a compact responsive grid with separate image, information and controls. The summary is sticky on large screens and static below 992px. Checkout is the primary action; Continue Shopping is secondary. Free UK delivery and demonstration notices are explicit.
- Checkout separates contact details and delivery address into numbered sections, with responsive fields, inline errors and an order summary displaying subtotal, free UK delivery and total. The payment button submits the existing checkout form from the summary, with a return link to the Shopping Bag. The summary is sticky on large screens.
- Confirmed, pending and cancelled payment pages use consistent responsive cards and status indicators. Confirmed payments show the order reference and appropriate navigation, including Order History for authenticated customers. Existing bounded pending-payment refresh behaviour is retained.

These changes refine the original wireframe intentions without expanding the mandatory feature scope. The final wireframe comparison is complete; production quality assurance remains tracked under FINAL01.

### Latest Refinement Changes — 3 December 2026

| Commit | Change |
| --- | --- |
| `d766db6` | Reduce excessive mobile product gallery spacing |
| `90c8b2a` | Refine responsive Shopping Bag layout and navigation |
| `6131f11` | Unify header logo and improve responsive navigation |
| `20f4488` | Add directional arrows to Shopping Bag actions |
| `4b0340e` | Refine responsive checkout layout and payment controls |
| `1f9df29` | Restore checkout details after payment cancellation (BUG03 #58) |
| `b725dfb` | Refine responsive payment status pages |

The exported local branch `feature/final-refinement` was clean at `b725dfb`; `main` and `origin/main` remained at `d5a488a`. This export is historical. PR #59 subsequently merged the refinement branch into `main` at `bff3673`. Final production verification remains pending.

### Resolved Defects Recorded for Traceability

| Issue | Defect | Status |
| --- | --- | --- |
| #56 | BUG01 — Prevent Duplicate Checkout Submissions | Closed — historical FEAT03 fix |
| #57 | BUG02 — Prevent Product Gallery Layout Shift | Closed — ENH01 fix |
| #58 | BUG03 — Restore Checkout Details After Payment Cancellation | Closed — final refinement fix |

BUG01 and BUG02 document previously resolved defects rather than new functionality. BUG03 restores contact and delivery information from the session-associated order for guest and registered customers. The lookup is restricted to the current customer profile and pending, cancelled or expired orders; explicit saved-address selection takes precedence. Customers can edit the restored details. Issue #58 records successful manual verification for both checkout types. No new database model is required. Final regression and production verification remain pending.

### Verification Status

The final local code quality and regression checks on 4 December 2026 passed on `feature/final-code-quality`.

### Final Code Quality Review — Task 4.6

Python formatting, unused imports, signal registration and relevant docstrings were reviewed. Pycodestyle 2.15.0 and Pyflakes 4.1.0 reported no findings. JSHint reported no findings using the local configuration for browser scripts and shared globals. The payment confirmation refresh script was moved into an external JavaScript file, with three additional Jest tests. No new runtime dependencies were introduced.

| Check | Result |
| --- | --- |
| Python (`pytest -q`) | PASS — 258 tests, 24 subtests (9.77 s) |
| Jest (`npm test`) | PASS — 10 tests, 3 suites (0.474 s) |
| Pycodestyle / Pyflakes / JSHint | PASS — no findings |
| Django system checks | PASS — 0 issues |
| Migration consistency | PASS — no changes detected |
| Git whitespace / working tree | PASS — clean |

The initial Django deployment check reported four warnings (W004, W008, W012 and W016). These were subsequently resolved locally on 8 December 2026 through the production security configuration described above; production verification remains pending. Formal rendered HTML/CSS validation and production QA remain pending. The final code-quality changes were merged via PR #60 and deployed to Heroku release `v42` on 4 December 2026. Task 4.7 is in progress. A subsequent regression run covering the security configuration passed on 8 December 2026; see [TESTING.md](TESTING.md#production-security-regression--8-december-2026).

### Link and Resource Verification — Task 4.7

On 8 December 2026, targeted P5.2 verification passed all 85 checks: 24 local documentation file references, 30 Markdown anchors, seven external documentation URLs, 17 named Django routes, six local static resources and the Bootstrap CSS CDN. No application code changes were required. Existing Task 4.6 code-quality evidence was reused. Final production navigation and asset delivery checks remain pending. See [TESTING.md](TESTING.md#link-and-resource-verification--8-december-2026) for the scope and results.

### Static Asset and Performance Optimisation — 3 December 2026

The homepage and shared static assets were refined following a local mobile Lighthouse performance score of 80. The changes preserve the existing design and functionality while reducing unnecessary downloads.

- Replaced the homepage placeholder with an AI-generated kitesurfing lifestyle hero image, with descriptive alternative text, explicit dimensions and high fetch priority.
- Added responsive WebP hero variants (400 × 225, 800 × 450 and 1200 × 675 pixels) using `srcset` and `sizes`; the original 1672 × 941 image is retained.
- Resized the primary logo to 432 × 144 pixels and removed the unused compact logo from the application static directory and its unused CSS rule.
- Added 360 × 240 WebP category variants alongside the existing 600 × 400 images, with responsive source selection and fallback handling.
- Subset the self-hosted Inter variable WOFF2 font to Latin characters and selected combining marks, punctuation, currency and other symbols, retaining the existing CSS font configuration and licence file.
- Enabled 24-hour browser caching for S3 static assets (see [AWS S3 Configuration](#aws-s3-configuration)).

Pillow was used for offline image optimisation. FontTools 4.69.1 and Brotli 1.2.1 were installed in a separate virtual environment under `local_assets/`, which also contains original asset backups and is excluded from Git. No new application runtime dependencies were introduced.

| Asset | Before | After |
| --- | ---: | ---: |
| Primary logo | 226.1 KiB | 15.2 KiB |
| Inter variable font | 344 KiB | 187 KiB |
| Hero image | 213.7 KiB | 27 / 75.9 / 131.4 KiB (responsive variants) |
| Accessories category | 41.4 KiB | 13.6 KiB (small variant) |
| Boards category | 34.5 KiB | 11.9 KiB (small variant) |
| Kites category | 25.6 KiB | 8.7 KiB (small variant) |

#### Inter Font Verification — 8 December 2026

The tracked font assets are `static/fonts/InterVariable.woff2` and `static/fonts/LICENSE.txt`. The original and optimised fonts were inspected using FontTools on 8 December 2026.

| Metric | Original | Optimised |
| --- | ---: | ---: |
| File size | 343.98 KiB | 186.61 KiB |
| Unicode characters | 2,852 | 790 |
| Glyphs | 2,937 | 1,662 |
| Weight axis (wght) | 100–900 | 100–900 |
| Optical size axis (opsz) | 14–32 | 14–32 |

The file size reduction was 157.38 KiB (45.75%). All selected required characters passed verification, including the English alphabet, digits, common punctuation and currency symbols such as £. Both variable font axes and their default values were preserved. The original copyright notice and embedded SIL Open Font License 1.1 metadata were retained. The accompanying licence permits modification and redistribution and does not specify a Reserved Font Name. The CSS retains the variable weight range of 100–900 and `font-display: swap`.

The Lighthouse improvement reflects the combined asset optimisations, not the font change alone. Character verification was limited to the selected character set and does not establish complete multilingual coverage.

Chrome DevTools Network inspection confirmed successful delivery of the optimised assets from S3. The observed desktop network run recorded 15 requests and approximately 429 kB transferred.

#### Lighthouse Results — 3 December 2026

| Page | Lighthouse device | Performance | Accessibility | Best Practices |
| --- | --- | ---: | ---: | ---: |
| Home — before optimisation | Mobile | 80 | 100 | 100 |
| Home — after optimisation | Mobile | 96 | 100 | 100 |
| Home — after optimisation | Desktop | 99 | 100 | 100 |
| Products — after optimisation | Mobile | 93 | 100 | 100 |

The observed mobile homepage performance score improved by 16 points. All three audited categories scored at least 90 in the recorded post-optimisation runs. These are individual Lighthouse measurements from localhost (`127.0.0.1:8000`) with S3 asset delivery, not production measurements or comprehensive accessibility certification. Scores may vary between runs. SEO was not included in the supplied reports.

| Regression check | Result |
| --- | --- |
| `pytest -q` | PASS — 258 tests, 24 subtests (9.61 seconds) |
| `python manage.py check` | PASS — 0 issues |
| S3 logo HTTP response and cache header | PASS |

**Status:** Optimisation implemented and locally verified. Remaining page audits, final deployment and production verification are pending.

---

### Customer Account — Wireframe Review

The original wireframes proposed a separate account dashboard with sidebar navigation on desktop and a navigation list on mobile.

The final implementation uses a unified, responsive My Profile page, providing direct access to personal details, delivery addresses, order history and account deletion.

This design reduces unnecessary navigation steps while retaining the planned account management functionality.

The layout was visually reviewed on desktop, tablet (768px) and mobile (440px).

**Result:** PASS — No further layout changes required.

### Header and Footer — Final Layout Review

The shared header and footer were visually reviewed on desktop, tablet (768px) and mobile (440px).

The final implementation provides:

- Consistent branding across screen sizes.
- Responsive navigation with a collapsible mobile menu.
- A visible shopping bag icon and item count across screen sizes.
- A consistent footer containing copyright information and a demonstration store disclaimer.

**Result:** PASS — No further layout changes required.

### Final Wireframe Review Summary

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

#### Significant Design Differences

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

The final implementation retains the planned functionality while incorporating justified usability and responsive design improvements.

The original wireframes are retained as evidence of the initial design and planning process.

**Status:** Task 4.5 completed — visual wireframe comparison. US17 and final production responsive and accessibility verification remain open.

## AI Tools Usage

### Wireframe Design

OpenAI ChatGPT image generation was used to create initial desktop and mobile wireframes based on the project's sitemap, requirements and UX decisions. The layouts were reviewed and simplified to avoid adding functionality beyond the agreed user stories.

### Logo and Visual Design

OpenAI ChatGPT image generation was also used to create the KiteSurf Store logo concepts, the standalone kitesurfer symbol and the visual style-guide mockup. The user selected the teal-based Coastal Minimal palette and Inter typography after reviewing alternatives. AI-assisted images were used for design exploration; the website's functional interface will be implemented in HTML, CSS, Bootstrap and Django templates rather than embedding the mockup as a page image.

The visual concept includes illustrative product images and names. These are design placeholders, not verified photographs or accurate specifications of products for sale. Any third-party product imagery used in the finished site will require appropriate usage rights and attribution where applicable.

### Homepage Category Imagery

OpenAI ChatGPT image generation was used to create illustrative equipment category images for Accessories, Boards and Kites during ENH02.

The images follow the project's Coastal Minimal visual identity and were optimised to WebP format for website delivery.

These images are illustrative category artwork rather than photographs of specific products offered for sale.

### Homepage Hero Imagery

OpenAI ChatGPT image generation was used to create the homepage lifestyle hero image depicting a family with kitesurfing equipment on a beach. The image is illustrative AI-generated artwork, not a photograph of actual customers. Responsive WebP variants were produced using Pillow during FINAL01. ChatGPT also assisted with performance optimisation planning and implementation guidance.
