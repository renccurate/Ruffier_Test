class FinalWin(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_appear()
        self.show()

    def results(self):
        if self.exp.age < 7:
            self.index = 0
            return "there is no data for this age"

        self.index = (4 * (int(self.exp.t1) + int(self.exp.t2) + int(self.exp.t3)) - 200) / 10

        if self.exp.age in (7, 8):
            if self.index >= 21:
                return txt_res1
            elif self.index >= 17:
                return txt_res2
            elif self.index >= 12:
                return txt_res3
            elif self.index >= 6.5:
                return txt_res4
            else:
                return txt_res5

        elif self.exp.age in (9, 10):
            if self.index >= 19.5:
                return txt_res1
            elif self.index >= 15.5:
                return txt_res2
            elif self.index >= 10.5:
                return txt_res3
            elif self.index >= 5:
                return txt_res4
            else:
                return txt_res5

        elif self.exp.age in (11, 12):
            if self.index >= 18:
                return txt_res1
            elif self.index >= 14:
                return txt_res2
            elif self.index >= 9:
                return txt_res3
            elif self.index >= 3.5:
                return txt_res4
            else:
                return txt_res5

        elif self.exp.age in (13, 14):
            if self.index >= 16.5:
                return txt_res1
            elif self.index >= 12.5:
                return txt_res2
            elif self.index >= 7.5:
                return txt_res3
            elif self.index >= 2:
                return txt_res4
            else:
                return txt_res5

        else:  # age >= 15
            if self.index >= 15:
                return txt_res1
            elif self.index >= 11:
                return txt_res2
            elif self.index >= 6:
                return txt_res3
            elif self.index >= 0.5:
                return txt_res4
            else:
                return txt_res5
