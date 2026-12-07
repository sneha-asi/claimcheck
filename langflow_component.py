"""Paste into a Langflow Custom Component in the ClaimCheck demo."""
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output
from lfx.schema.message import Message


class ClaimCheckRetrieval(Component):
    display_name = "ClaimCheck Dataset Retrieval"
    description = "Retrieve cited fictional claim and historical health award examples."
    inputs = [
        MessageTextInput(name="question", display_name="Question", required=True),
    ]
    outputs = [Output(name="context", display_name="Retrieved context", method="search")]

    def search(self) -> Message:
        from claimcheck import retrieve

        return Message(text=retrieve(str(self.question)) or "No relevant examples were found.")
