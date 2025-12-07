REGISTRY = {}

class AnalyzerMeta(type):
    def __new__(cls, name, bases, attrs):
        new_class = super().__new__(cls, name, bases, attrs)
        if name != "BaseAnalyzer":
            REGISTRY[name] = new_class
        return new_class


class BaseAnalyzer(metaclass=AnalyzerMeta):
    pass
