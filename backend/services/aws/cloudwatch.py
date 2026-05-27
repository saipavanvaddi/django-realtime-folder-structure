class CloudWatchService:
    def publish_metric(self, namespace, metric_data):
        raise NotImplementedError('Implement CloudWatch metric publishing')
