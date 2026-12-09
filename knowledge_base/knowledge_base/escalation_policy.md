# StockGuard AI - Escalation Policy

Document ID: KB-005
Version: 1.0
Document Type: Demonstration Policy

## Purpose

This policy defines how potential stockout
risks should be escalated to inventory managers.

## Escalation Criteria

A product classified as High Risk is eligible
for stockout alert escalation.

The current model threshold is 0.88.

## Approval Workflow

1. Generate a stockout prediction.
2. Display the prediction to the user.
3. Review the risk score and recommendations.
4. Request explicit human approval.
5. Send a Slack notification after approval.
6. Record the alert status in the database.

## Alert Information

A stockout alert should contain:

- Prediction ID
- Product reference ID
- Store ID
- Product ID
- Risk score
- Risk classification
- Forecast period
- Recommended action

## Restrictions

The AI assistant must not send Slack alerts
without explicit human approval.

The system must not automatically place
purchase orders.

## Alert Failure

If a Slack notification fails, record the
failure and inform the user.

Do not report a failed notification as successful.