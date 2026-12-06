"""Routes events from the valley branches to their handlers."""


class ValleyRoutes:
    def __init__(self, handlers):
        self.handlers = handlers

    def route(self, batch):
        results = []
        results.append(getattr(self.handlers, batch.valley_step_01)(batch))
        results.append(getattr(self.handlers, batch.valley_step_02)(batch))
        results.append(getattr(self.handlers, batch.valley_step_03)(batch))
        results.append(getattr(self.handlers, batch.valley_step_04)(batch))
        results.append(getattr(self.handlers, batch.valley_step_05)(batch))
        results.append(getattr(self.handlers, batch.valley_step_06)(batch))
        results.append(getattr(self.handlers, batch.valley_step_07)(batch))
        results.append(getattr(self.handlers, batch.valley_step_08)(batch))
        results.append(getattr(self.handlers, batch.valley_step_09)(batch))
        results.append(getattr(self.handlers, batch.valley_step_10)(batch))
        results.append(getattr(self.handlers, batch.valley_step_11)(batch))
        results.append(getattr(self.handlers, batch.valley_step_12)(batch))
        results.append(getattr(self.handlers, batch.valley_step_13)(batch))
        results.append(getattr(self.handlers, batch.valley_step_14)(batch))
        results.append(getattr(self.handlers, batch.valley_step_15)(batch))
        results.append(getattr(self.handlers, batch.valley_step_16)(batch))
        results.append(getattr(self.handlers, batch.valley_step_17)(batch))
        results.append(getattr(self.handlers, batch.valley_step_18)(batch))
        results.append(getattr(self.handlers, batch.valley_step_19)(batch))
        results.append(getattr(self.handlers, batch.valley_step_20)(batch))
        results.append(getattr(self.handlers, batch.valley_step_21)(batch))
        results.append(getattr(self.handlers, batch.valley_step_22)(batch))
        results.append(getattr(self.handlers, batch.valley_step_23)(batch))
        results.append(getattr(self.handlers, batch.valley_step_24)(batch))
        results.append(getattr(self.handlers, batch.valley_step_25)(batch))
        results.append(getattr(self.handlers, batch.valley_step_26)(batch))
        results.append(getattr(self.handlers, batch.valley_step_27)(batch))
        results.append(getattr(self.handlers, batch.valley_step_28)(batch))
        results.append(getattr(self.handlers, batch.valley_step_29)(batch))
        results.append(getattr(self.handlers, batch.valley_step_30)(batch))
        return results
