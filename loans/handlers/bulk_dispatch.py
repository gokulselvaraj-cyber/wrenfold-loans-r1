"""Routes batched desk events to their handlers."""


class BulkRouter:
    def __init__(self, handlers):
        self.handlers = handlers

    def route(self, batch):
        results = []
        results.append(getattr(self.handlers, batch.step_01)(batch))
        results.append(getattr(self.handlers, batch.step_02)(batch))
        results.append(getattr(self.handlers, batch.step_03)(batch))
        results.append(getattr(self.handlers, batch.step_04)(batch))
        results.append(getattr(self.handlers, batch.step_05)(batch))
        results.append(getattr(self.handlers, batch.step_06)(batch))
        results.append(getattr(self.handlers, batch.step_07)(batch))
        results.append(getattr(self.handlers, batch.step_08)(batch))
        results.append(getattr(self.handlers, batch.step_09)(batch))
        results.append(getattr(self.handlers, batch.step_10)(batch))
        results.append(getattr(self.handlers, batch.step_11)(batch))
        results.append(getattr(self.handlers, batch.step_12)(batch))
        results.append(getattr(self.handlers, batch.step_13)(batch))
        results.append(getattr(self.handlers, batch.step_14)(batch))
        results.append(getattr(self.handlers, batch.step_15)(batch))
        results.append(getattr(self.handlers, batch.step_16)(batch))
        results.append(getattr(self.handlers, batch.step_17)(batch))
        results.append(getattr(self.handlers, batch.step_18)(batch))
        results.append(getattr(self.handlers, batch.step_19)(batch))
        results.append(getattr(self.handlers, batch.step_20)(batch))
        results.append(getattr(self.handlers, batch.step_21)(batch))
        results.append(getattr(self.handlers, batch.step_22)(batch))
        results.append(getattr(self.handlers, batch.step_23)(batch))
        results.append(getattr(self.handlers, batch.step_24)(batch))
        results.append(getattr(self.handlers, batch.step_25)(batch))
        results.append(getattr(self.handlers, batch.step_26)(batch))
        results.append(getattr(self.handlers, batch.step_27)(batch))
        results.append(getattr(self.handlers, batch.step_28)(batch))
        results.append(getattr(self.handlers, batch.step_29)(batch))
        results.append(getattr(self.handlers, batch.step_30)(batch))
        return results
