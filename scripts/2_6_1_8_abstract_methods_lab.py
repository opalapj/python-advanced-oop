import abc
from datetime import datetime
from time import sleep


class ScannerBluePrint(abc.ABC):
    @abc.abstractmethod
    def scan_document(self):
        pass

    @abc.abstractmethod
    def get_scanner_status(self):
        pass


class PrinterBluePrint(abc.ABC):
    @abc.abstractmethod
    def print_document(self):
        pass

    @abc.abstractmethod
    def get_printer_status(self):
        pass


class MFD1(ScannerBluePrint, PrinterBluePrint):
    def __init__(self, s_resolution, s_serial_number, p_resolution, p_serial_number):
        self.s_resolution = s_resolution
        self.s_serial_number = s_serial_number
        self.p_resolution = p_resolution
        self.p_serial_number = p_serial_number
        self.p_oper_history = []
        self.p_cnt = 0

    def scan_document(self):
        return print("Document has been scanned.")

    def get_scanner_status(self):
        return print(
            "Max. resolution:",
            self.s_resolution,
            "\nSerial number:",
            self.s_serial_number,
        )

    def print_document(self):
        self.p_cnt += 1
        timestamp = datetime.now()  # get current time using now() method
        string_timestamp = timestamp.strftime(
            "%Y-%m-%d %H:%M:%S"
        )  # convert timestamp to human-readable string
        operation = str(self.p_cnt) + ". printing: " + string_timestamp
        self.p_oper_history.append(operation)
        return print("Document has been printed.")

    def get_printer_status(self):
        return print(
            "Max. resolution:",
            self.p_resolution,
            "\nSerial number:",
            self.p_serial_number,
        )


class MFD2(MFD1):

    def __init__(self, s_resolution, s_serial_number, p_resolution, p_serial_number):
        MFD1.__init__(
            self, s_resolution, s_serial_number, p_resolution, p_serial_number
        )
        # super().__init__(s_resolution, s_serial_number, p_resolution, p_serial_number)

    def get_printer_history(self):
        print("Printer history:")
        for operation in self.p_oper_history:
            print(operation)


class MFD3(MFD2):

    def __init__(self, s_resolution, s_serial_number, p_resolution, p_serial_number):
        MFD1.__init__(
            self, s_resolution, s_serial_number, p_resolution, p_serial_number
        )
        # super().__init__(s_resolution, s_serial_number, p_resolution, p_serial_number)

    @staticmethod
    def fax_document():
        return print("Document has been faxed.")


cheap_device = MFD1("854x480", "s123", "854x480", "p123")
cheap_device.get_scanner_status()
cheap_device.get_printer_status()
cheap_device.scan_document()
cheap_device.print_document()

medium_price_device = MFD2("1280x720", "s456", "1280x720", "p456")
medium_price_device.get_scanner_status()
medium_price_device.get_printer_status()
medium_price_device.scan_document()
medium_price_device.print_document()
medium_price_device.get_printer_history()
sleep(3)
medium_price_device.print_document()
medium_price_device.get_printer_history()
sleep(3)
medium_price_device.print_document()
medium_price_device.get_printer_history()

premium_device = MFD3("1920x1080", "s789", "1920x1080", "p789")
premium_device.get_scanner_status()
premium_device.get_printer_status()
premium_device.scan_document()
premium_device.print_document()
premium_device.get_printer_history()
sleep(3)
premium_device.print_document()
premium_device.get_printer_history()
sleep(3)
premium_device.print_document()
premium_device.get_printer_history()
premium_device.fax_document()
