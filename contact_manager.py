from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

# Database setup
engine = create_engine("sqlite:///contacts.db", echo=True)

Base = declarative_base()

# Contact model
class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    phone = Column(String)
    favorite = Column(Boolean, default=False)

    def __repr__(self):
        return (
            f"Contact(id={self.id}, "
            f"name='{self.first_name} {self.last_name}', "
            f"email='{self.email}', "
            f"phone='{self.phone}', "
            f"favorite={self.favorite})"
        )


# Create table
Base.metadata.create_all(engine)

# Session setup
Session = sessionmaker(bind=engine)
session = Session()


# CRUD Functions

def add_contact(first_name, last_name, email, phone=None):
    contact = Contact(
        first_name=first_name,
        last_name=last_name,
        email=email,
        phone=phone
    )
    session.add(contact)
    session.commit()
    print(f"Added: {first_name} {last_name}")


def list_contacts():
    contacts = session.query(Contact).order_by(Contact.last_name).all()

    print("\n--- Contact List ---")
    for contact in contacts:
        print(contact)

    return contacts


def find_contact(email):
    contact = session.query(Contact).filter_by(email=email).first()

    if contact:
        print("\nFound Contact:")
        print(contact)
    else:
        print(f"\nNo contact found with email: {email}")

    return contact


def update_phone(email, new_phone):
    contact = session.query(Contact).filter_by(email=email).first()

    if contact:
        contact.phone = new_phone
        session.commit()
        print(f"Updated phone for {email}")
    else:
        print(f"No contact found with email: {email}")


def toggle_favorite(email):
    contact = session.query(Contact).filter_by(email=email).first()

    if contact:
        contact.favorite = not contact.favorite
        session.commit()
        print(
            f"Favorite status for {email} is now {contact.favorite}"
        )
    else:
        print(f"No contact found with email: {email}")


def delete_contact(email):
    contact = session.query(Contact).filter_by(email=email).first()

    if contact:
        session.delete(contact)
        session.commit()
        print(f"Deleted contact: {email}")
    else:
        print(f"No contact found with email: {email}")


# Demonstration
if __name__ == "__main__":

    # Add 5+ contacts
    add_contact(
        "John",
        "Smith",
        "john.smith@email.com",
        "555-1111"
    )

    add_contact(
        "Sarah",
        "Johnson",
        "sarah.j@email.com",
        "555-2222"
    )

    add_contact(
        "Mike",
        "Brown",
        "mike.brown@email.com",
        "555-3333"
    )

    add_contact(
        "Emily",
        "Davis",
        "emily.davis@email.com"
    )

    add_contact(
        "Chris",
        "Wilson",
        "chris.w@email.com",
        "555-5555"
    )

    # List all contacts
    list_contacts()

    # Find a contact
    find_contact("mike.brown@email.com")

    # Update phone number
    update_phone(
        "emily.davis@email.com",
        "555-4444"
    )

    # Toggle favorite status
    toggle_favorite("john.smith@email.com")
    toggle_favorite("sarah.j@email.com")

    # Show updated list
    print("\nAfter Updates:")
    list_contacts()

    # Delete a contact
    delete_contact("chris.w@email.com")

    # Final list
    print("\nAfter Deletion:")
    list_contacts()

    session.close()