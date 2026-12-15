
class AttrDict(dict):
    def __getattr__(self, name):
        try:
            return self[name]
        except Exception as e:
            return None
