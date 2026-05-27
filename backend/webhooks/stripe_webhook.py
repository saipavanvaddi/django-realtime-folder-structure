def handle_stripe_event(event):
    # TODO: decode and process Stripe webhook payload
    return {'status': 'received', 'event_type': event.get('type')}
