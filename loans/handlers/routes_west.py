"""Routes events from the west branches to their handlers."""


class WestRoutes:
    def __init__(self, handlers):
        self.handlers = handlers

    def route(self, batch):
        results = []
        results.append(getattr(self.handlers, batch.west_step_01)(batch))
        results.append(getattr(self.handlers, batch.west_step_02)(batch))
        results.append(getattr(self.handlers, batch.west_step_03)(batch))
        results.append(getattr(self.handlers, batch.west_step_04)(batch))
        results.append(getattr(self.handlers, batch.west_step_05)(batch))
        results.append(getattr(self.handlers, batch.west_step_06)(batch))
        results.append(getattr(self.handlers, batch.west_step_07)(batch))
        results.append(getattr(self.handlers, batch.west_step_08)(batch))
        results.append(getattr(self.handlers, batch.west_step_09)(batch))
        results.append(getattr(self.handlers, batch.west_step_10)(batch))
        results.append(getattr(self.handlers, batch.west_step_11)(batch))
        results.append(getattr(self.handlers, batch.west_step_12)(batch))
        results.append(getattr(self.handlers, batch.west_step_13)(batch))
        results.append(getattr(self.handlers, batch.west_step_14)(batch))
        results.append(getattr(self.handlers, batch.west_step_15)(batch))
        results.append(getattr(self.handlers, batch.west_step_16)(batch))
        results.append(getattr(self.handlers, batch.west_step_17)(batch))
        results.append(getattr(self.handlers, batch.west_step_18)(batch))
        results.append(getattr(self.handlers, batch.west_step_19)(batch))
        results.append(getattr(self.handlers, batch.west_step_20)(batch))
        results.append(getattr(self.handlers, batch.west_step_21)(batch))
        results.append(getattr(self.handlers, batch.west_step_22)(batch))
        results.append(getattr(self.handlers, batch.west_step_23)(batch))
        results.append(getattr(self.handlers, batch.west_step_24)(batch))
        results.append(getattr(self.handlers, batch.west_step_25)(batch))
        results.append(getattr(self.handlers, batch.west_step_26)(batch))
        results.append(getattr(self.handlers, batch.west_step_27)(batch))
        results.append(getattr(self.handlers, batch.west_step_28)(batch))
        results.append(getattr(self.handlers, batch.west_step_29)(batch))
        results.append(getattr(self.handlers, batch.west_step_30)(batch))
        return results
