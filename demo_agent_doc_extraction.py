from agentic_doc.parse import parse
from pydantic import BaseModel, Field, EmailStr


class Candidate(BaseModel):
    name: str = Field(
        ...,
        description="Name of the candidate"
    )
    email: EmailStr = Field(
        ...,
        description="Email-ID of the candidate"
    )
    education: str = Field(
        ...,
        description="Education of the candidate"
    )


def main():
    document_path = "/home/dii2pi/Documents/Misc/Resume_Ishan_Dindorkar_v_1_6.pdf"
    # document_path = "/home/dii2pi/Downloads/sample-tables.pdf"

    # Parse a local file
    # result = parse(document_path)
    # print(result[0].markdown)  # Get the extracted data as markdown
    # print(result[0].chunks)  # Get the extracted data as structured chunks of content


    # Extraction of information from document using a defined data model
    results = parse(document_path, extraction_model=Candidate)
    fields = results[0].extraction
    metadata = results[0].extraction_metadata
    print(f"Field value: {fields.name}, confidence: {metadata.name.confidence}")
    print(f"Field value: {fields.email}, confidence: {metadata.email.confidence}")
    print(f"Field value: {fields.education}, confidence: {metadata.education.confidence}")


if __name__ == "__main__":
    main()
