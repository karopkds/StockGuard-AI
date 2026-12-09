# StockGuard AI - Replenishment Policy

Document ID: KB-001
Version: 1.0
Document Type: Demonstration Policy

## Purpose

This policy provides guidelines for reviewing products
that are at risk of running out of stock.

## Stockout Risk Assessment

StockGuard AI uses a machine learning model to
identify potential stockouts within a seven-day
forecast window.

The current model classification threshold is 0.88.

A risk score greater than or equal to 0.88 is
classified as High Risk.

## Replenishment Guidelines

When a product is classified as High Risk:

1. Review the available inventory.
2. Review recent sales and stockout history.
3. Check pending purchase orders.
4. Confirm supplier lead times.
5. Evaluate whether replenishment is required.

## Human Approval

All replenishment decisions must be reviewed
and approved by the inventory manager.

StockGuard AI must not automatically place
purchase orders.

## Data Limitations

The historical dataset does not provide current
inventory quantities or supplier lead times.

Therefore, the system must not recommend an exact
reorder quantity without additional verified data.