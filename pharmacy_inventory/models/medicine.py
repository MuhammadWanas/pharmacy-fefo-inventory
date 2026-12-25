class Medicine:
    def __init__(
        self,
        name: str,
        active_ingredient: str | None = None,
        strength: str | None = None,
        dosage_form: str | None = None,
        id: int | None = None,
    ) -> None:
        self.id = id
        self.name = name
        self.active_ingredient = active_ingredient
        self.strength = strength
        self.dosage_form = dosage_form

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("Medicine name must be a string.")
        value = value.strip()
        if not value:
            raise ValueError("Medicine name cannot be empty.")
        self._name = value

    def __repr__(self) -> str:
        return f"Medicine(id={self.id}, name={self.name!r})"
