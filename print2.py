import win32print

printer_name = "XP-80C"  # Make sure it's exactly as shown in your settings

hPrinter = win32print.OpenPrinter(printer_name)
hJob = win32print.StartDocPrinter(hPrinter, 1, ("Receipt", None, "RAW"))
win32print.StartPagePrinter(hPrinter)

# ESC @ = init, \n = line feed, \x1D\x56\x00 = full cut
raw_data = (
    b'\x1B\x40'                        # Initialize
    b'Hello from Python!\n'           # Your receipt text
    b'\n\n\n\n\n'                     # Feed paper (important before cutting)
    b'\x1D\x56\x00'                   # Full cut
)
win32print.WritePrinter(hPrinter, raw_data)

win32print.EndPagePrinter(hPrinter)
win32print.EndDocPrinter(hPrinter)
win32print.ClosePrinter(hPrinter)
