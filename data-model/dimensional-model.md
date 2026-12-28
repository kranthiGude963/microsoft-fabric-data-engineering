# Data Model Design

## Overview

This document describes a standardized data model for integrating order, invoice and product information from multiple regional source systems.

## 1. Order Header

Stores information at the order level.

| Column | Data Type | Description |
|---|---|---|
| OrderID | VARCHAR | Unique order identifier |
| CustomerID | VARCHAR | Customer identifier |
| OrderDate | DATE | Date the order was created |
| RequestedDate | DATE | Customer requested delivery date |
| ConfirmationDate | DATE | Order confirmation date |
| SourceSystem | VARCHAR | Originating system |

## 2. Order Line

Stores individual items associated with an order.

| Column | Data Type | Description |
|---|---|---|
| OrderLineID | INT | Unique order line identifier |
| OrderID | VARCHAR | Reference to order header |
| ProductID | VARCHAR | Product identifier |
| Quantity | DECIMAL | Ordered quantity |
| UnitPrice | DECIMAL | Price per unit |
| LineAmount | DECIMAL | Total line amount |

## 3. Invoice Header

Stores invoice-level information.

| Column | Data Type | Description |
|---|---|---|
| InvoiceID | VARCHAR | Unique invoice identifier |
| OrderID | VARCHAR | Related order |
| InvoiceDate | DATE | Invoice date |
| CustomerID | VARCHAR | Customer identifier |
| SourceSystem | VARCHAR | Originating system |

## 4. Invoice Line

Stores individual invoiced items.

| Column | Data Type | Description |
|---|---|---|
| InvoiceLineID | INT | Unique invoice line identifier |
| InvoiceID | VARCHAR | Reference to invoice header |
| ProductID | VARCHAR | Product identifier |
| Quantity | DECIMAL | Invoiced quantity |
| LineAmount | DECIMAL | Invoice line amount |

## 5. Product Master

Stores standardized product information.

| Column | Data Type | Description |
|---|---|---|
| ProductID | VARCHAR | Product identifier |
| ProductName | VARCHAR | Product description |
| ProductCategory | VARCHAR | Product category |
| SourceSystem | VARCHAR | Originating system |

## Relationships

- One order header can have multiple order lines.
- One invoice header can have multiple invoice lines.
- An order can be associated with one or more invoices.
- Product information is shared across order and invoice lines.

## Design Considerations

- Use consistent identifiers across source systems.
- Preserve source-system traceability.
- Validate relationships between header and line records.
- Maintain consistent data types and business definitions.

Note: This is an anonymized portfolio data model, not a copy of any employer's production schema.
