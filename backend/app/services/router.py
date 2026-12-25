
ROUTING_RULES = {
    "UserRegistered": ["email"],
    "PaymentSuccessful": ["email"],
    "TaskAssigned": ["in-app"],
    "SecurityAlert": ["email", "sms"],
    "OrderShipped": ["email"]
}


def route_event(event_type: str):
    channels = ROUTING_RULES.get(event_type, [])

    return channels
