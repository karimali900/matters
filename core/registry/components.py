def build_components():
    return {
        "sentiment": DummySentiment(),
        "embedder": RealEmbedder(),
        "clustering": StreamClusterer(),
    }
