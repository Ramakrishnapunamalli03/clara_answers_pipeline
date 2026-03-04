# Changelog for benselectric

**Updated At**: 2026-03-04T22:38:00

## business_hours
- **Was**: `null`
- **Now**: `{"days": "Mon-Fri", "start": "08:00", "end": "17:00", "timezone": "MST"}`

## services_supported
- **Was**: `["lighting fix", "panel upgrades", "emergencies"]`
- **Now**: `["lighting fix", "panel upgrades", "residential", "light commercial"]`

## emergency_definition
- **Was**: `["power outages", "sparking panels"]`
- **Now**: `["power outages", "sparking panels", "electrical fires (tell them to call 911 first)"]`

## emergency_routing_rules
- **Was**: `{"who_to_call": "on-call tech", "order": 1, "fallback": "Take message"}`
- **Now**: `{"who_to_call": "403-870-8494", "order": 1, "fallback": "Dispatch will contact in 15 mins"}`

## non_emergency_routing_rules
- **Was**: `"Take info for morning callback"`
- **Now**: `"Take name, number, address, issue."`

## call_transfer_rules
- **Was**: `null`
- **Now**: `{"timeouts": "30 seconds", "retries": 1, "what_to_say_if_fails": "We have received your emergency request, dispatch will contact within 15 min."}`

## integration_constraints
- **Was**: `null`
- **Now**: `"No commercial high-voltage wiring"`

## questions_or_unknowns
- **Was**: `["Business hours not specified", "Timezone missing", "Exact transfer number missing"]`
- **Now**: `[]`

## after_hours_flow_summary
- **Was**: `"Identify if emergency. If yes, transfer. If not, record info."`
- **Now**: `"Greet -> Ask Emergency -> If Fire, 911 -> If Other emergency, collect info -> Transfer to 403-870-8494 -> If fail after 30s tell them dispatch will contact in 15min -> Close."`

## office_hours_flow_summary
- **Was**: `"Transfer to office manager"`
- **Now**: `"Greet -> Take info -> Will call back to schedule -> Close."`

## notes
- **Was**: `"Client needs 24/7 dispatching"`
- **Now**: `"Updated via onboarding call."`
