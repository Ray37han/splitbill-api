from pydantic import BaseModel, Field # type: ignore


class GroupCreate(BaseModel):
    name: str = Field(..., min_length=1)
    members: list[str] = Field(..., min_length=1)


class GroupOut(BaseModel):
    id: int
    name: str
    members: list[str]


class ExpenseCreate(BaseModel):
    payer: str
    amount: float = Field(..., gt=0)
    split_among: list[str] = Field(..., min_length=1)
    description: str = ""


class Settlement(BaseModel):
    from_member: str
    to_member: str
    amount: float


class BalanceOut(BaseModel):
    group_id: int
    net_balances: dict[str, float]
    settlements: list[Settlement]
