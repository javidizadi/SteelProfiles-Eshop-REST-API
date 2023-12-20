from datetime import datetime

from pydantic import BaseModel, HttpUrl

from core.config import settings

_DATETIME_FORMAT = "%Y/%m/%d %H:%M:%S"


class PaymentVerificationResult(BaseModel):
    is_success: bool
    message: str
    masked_card_number: str | None
    hashed_card_number: str | None
    shaparak_ref_number: str | None


class TransactionCheckResult(BaseModel):
    is_success: bool
    message: str
    trace_number: int | None
    reference_number: int | None
    transaction_date: datetime | None
    transaction_ref_id: str | None
    invoice_num: str | None
    invoice_date: datetime | None
    merchant_code: int | None
    terminal_code: int | None
    amount_rial: float | None


class PaymentGatewayService:
    def __init__(
        self,
        merchant_code: str,
        terminal_id: str,
        redirect_url: HttpUrl,
        cert_file_path: str,
    ) -> None:
        self.merchant_code = merchant_code
        self.terminal_id = terminal_id
        self.redirect_url = redirect_url
        self.cert_file_path = cert_file_path

    def initialize(self):
        pass

    def create_portal(
        self,
        amount_rial: float,
        invoice_num: int,
        invoice_date: datetime,
        mobile: str | None,
        email: str | None,
    ) -> HttpUrl:
        pass

    def check_transaction(
        self, ref_id: str, invoice_num: str, invoice_date: datetime
    ) -> TransactionCheckResult:
        pass

    def verify_payment(
        self, amount_rial: str, invoice_num: str, invoice_date: datetime
    ) -> PaymentVerificationResult:
        pass


payment_gateway_service = PaymentGatewayService(
    redirect_url=settings.PAYMENT_GATEWAY_REDIRECT_URL,
    terminal_id=settings.PAYMENT_GATEWAY_TERMINAL_ID,
    merchant_code=settings.PAYMENT_GATEWAY_MERCHANT_CODE,
    cert_file_path=settings.PAYMENT_GATEWAY_PRIVATE_KEY_FILE_PATH.__str__(),
)


def masked_card_number_format(masked_card_number: str) -> str:
    return masked_card_number.replace("-", "")


def datetime_str(obj_in: datetime) -> str:
    return obj_in.strftime(_DATETIME_FORMAT)


def str_datetime(input: str) -> datetime:
    return datetime.strptime(input, _DATETIME_FORMAT)
