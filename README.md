# Django Save Method Tasks

Django Tasks: Overriding the save() Method

Task 1 — Auto Generate Slug (Easy)
Create a BlogPost model.

Fields:
- title
- content
- slug

Requirement:
Override save() so that:
- When a post is saved, the slug is automatically generated from the title.
- Use Django's slugify.
- Only generate slug if it is empty.


Task 2 — Auto Calculate Discount Price
Create a Product model.

Fields:
- name
- price
- discount_percent
- discount_price

Requirement:
Override save() so that:
discount_price = price - (price * discount_percent / 100)

Ensure discount_price is updated every time the product is saved.


Task 3 — Track First Publish Time
Create an Article model.

Fields:
- title
- content
- is_published
- published_at

Requirement:
Override save() so that:
- When is_published changes from False to True
- Set published_at to current datetime
- Do not change it again on later saves.


Task 4 — Automatically Set Order Number
Create an Order model.

Fields:
- customer_name
- order_number

Requirement:
Override save() so that order numbers look like:

ORD-0001
ORD-0002
ORD-0003

Hint:
Use Order.objects.count().


Task 5 — Prevent Price Reduction
Create a Product model.

Fields:
- name
- price

Requirement:
Override save() so that:
If an existing product's price is reduced, raise ValidationError.

Allowed:
Old price = 100 → New price = 120

Not allowed:
Old price = 100 → New price = 80


Task 6 — Automatically Assign User Profile Code
Create a UserProfile model.

Fields:
- user
- profile_code

Requirement:
Override save() so that:
profile_code format = USER-XXXX

Example:
USER-4821
USER-1042

Rules:
- Generate a random 4-digit number
- Ensure the code is unique.


Task 7 — Soft Delete Logic
Create a Document model.

Fields:
- title
- is_deleted
- deleted_at

Requirement:
Override save() so that:
If is_deleted = True → deleted_at = current datetime.

Do not overwrite if deleted_at is already set.


Task 8 — Prevent Duplicate Titles
Create a Course model.

Fields:
- title
- instructor

Requirement:
Override save() to prevent:
Same title by the same instructor.

Allowed:
Python (Alice)
Python (Bob)

Not allowed:
Python (Alice)
Python (Alice)

Raise ValidationError.


Task 9 — Automatically Resize Image
Create a Profile model.

Fields:
- user
- avatar

Requirement:
Override save() so that:
If image width > 300px → resize it to 300x300.

Hint:
Use Pillow library.


Task 10 — Audit Log Creation
Create two models:
Product
ProductLog

When a product is saved:
Create a log entry in ProductLog.

Log should store:
- product
- old_price
- new_price
- changed_at


Bonus Challenge — URL Shortener
Create a URLShortener model.

Fields:
- original_url
- short_code
- created_at

Requirement:
Override save() so that:
short_code = random 6 characters.

Example:
A3f9Zx
P8kL2Q

Constraints:
- Must be unique
- Generated automatically.