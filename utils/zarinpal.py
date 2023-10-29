from enum import Enum
from suds.client import Client


class VerificationStatus(Enum):
    Success = 'Success'
    AlreadyVerified = 'AlreadyVerified'
    Failed = 'Failed'


class VerificationResult:
    def __init__(self,
                 status: VerificationStatus,
                 status_code: int | None,
                 ref_id: str | None
                 ) -> None:
        self.status = status
        self.status_code = status_code
        self.ref_id = ref_id


class ZarinpalPortal:
    def __init__(self, mmerchant_id: str, webservice_url: str) -> None:
        self.mmerchant_id = mmerchant_id
        self.client = Client(webservice_url)

    def generate_pay(self, amount: float,
                     redirection_url: str,
                     description: str | None = None,
                     email: str | None = None,
                     mobile: str | None = None) -> str:
        result = self.client.service.PaymentRequest(
            self.mmerchant_id,
            amount,
            description,
            email,
            mobile,
            redirection_url
        )

        if result.status != 100:
            raise Exception("Failed to generate payment portal.")

        return f"https://www.zarinpal.com/pg/StartPay/{result.Authority}"

    def verify_transaction(self, authority: str,
                           amount: float,
                           status: str) -> VerificationResult:
        if status == 'OK':
            result = self.client.service.PaymentVerification(
                self.mmerchant_id, authority, amount)
            match result.Status:
                case 100:
                    status_result = VerificationStatus.Success
                    ref_id = result.RefID
                case 101:
                    status_result = VerificationStatus.AlreadyVerified
                    ref_id = result.RefID
                case _:
                    status_result = VerificationStatus.Failed
                    ref_id = None
            return VerificationResult(status_result, result.Status, ref_id)
        else:
            return VerificationResult(VerificationStatus.Failed, None, None)
