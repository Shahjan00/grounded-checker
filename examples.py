EXAMPLES = {
    "supported": (
        "Orders ship within 2 business days. Tracking is sent by email.",
        "Orders ship within 2 business days.",
        "Orders ship within 2 business days.",
    ),
    "unsupported": (
        "Applicants must submit the form within 14 days of receiving the notice.",
        "Applicants must submit the form within 30 days of receiving the notice.",
        "Applicants must submit the form within 14 days of receiving the notice.",
    ),
    "partly supported": (
        "The library lends books. Visitors can reserve a study room online.",
        "Visitors can reserve a study room online and borrow laptops.",
        "Visitors can reserve a study room online.",
    ),
    "contradiction": (
        "Visitors can reserve a study room online. The library does not lend laptops.",
        "Visitors can NOT reserve a study room online.",
        "Visitors can reserve a study room online.",
    ),
}
