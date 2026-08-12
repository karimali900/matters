class CoreState:

    def __init__(self):
        self.cluster = None
        self.topic = None
        self.stable_topic = None
        self.sentiment = None
        self.trend = None
        self.risk = None

    def update(self, result, topic, stable_topic, trend, risk):
        self.cluster = result.cluster
        self.topic = topic
        self.stable_topic = stable_topic
        self.sentiment = result.sentiment
        self.trend = trend
        self.risk = risk

    def snapshot(self):
        return self.__dict__
