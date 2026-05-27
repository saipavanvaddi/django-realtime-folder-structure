class StripeService:
    def charge(self, amount, currency, source):
        raise NotImplementedError('Implement Stripe charge logic')
