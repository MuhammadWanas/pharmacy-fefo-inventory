import pytest
from pharmacy_inventory.models.medicine import Medicine


def test_medicine_creation():
    panadol = Medicine(
        name="Panadol",
        active_ingredient="Paracetamol",
        strength="500 mg",
        dosage_form="Tablet",
    )
    assert panadol.name == "Panadol"
    assert panadol.active_ingredient == "Paracetamol"
    assert panadol.strength == "500 mg"
    assert panadol.dosage_form == "Tablet"
    assert panadol.id is None


def test_name_empty():
    with pytest.raises(ValueError):
        Medicine(
            name="",
            active_ingredient="Paracetamol",
            strength="500 mg",
            dosage_form="Tablet",
        )


def test_name_white_spaces():
    with pytest.raises(ValueError):
        Medicine(
            name="  ",
            active_ingredient="Paracetamol",
            strength="500 mg",
            dosage_form="Tablet",
        )


def test_name_strip():
    med = Medicine(
        name="  Aspirin  ",
        active_ingredient="Acetylsalicylic Acid",
        strength="100 mg",
        dosage_form="Tablet",
    )
    assert med.name == "Aspirin"


def test_optional_fields_default_to_none():
    med = Medicine(name="Panadol")
    assert med.active_ingredient is None
    assert med.strength is None
    assert med.dosage_form is None
    assert med.id is None


def test_name_must_be_string():
    with pytest.raises(TypeError):
        Medicine(name=None)
