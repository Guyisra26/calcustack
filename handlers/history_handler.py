from models.schames import FlavorEnum, PersistenceMethodEnum
from init_services import  postgres_repo, mongo_repo



class HistoryLogger:
    @staticmethod
    def log(flavor: FlavorEnum, operation: str, arguments: list[int], result: int):
        rawid = postgres_repo.insert_operation(flavor, operation, result, arguments)

        try:
            mongo_repo.insert_operation(rawid, flavor, operation, result, arguments)
        except Exception as e:
            try:
                postgres_repo.delete_by_rawid(rawid)
            finally:
                raise e




    @staticmethod
    def get_history(flavor: FlavorEnum | None, persistence_method: PersistenceMethodEnum = PersistenceMethodEnum.POSTGRES):
            if persistence_method == PersistenceMethodEnum.POSTGRES:
                return postgres_repo.fetch_history(flavor)

            if persistence_method == PersistenceMethodEnum.MONGO:
                return mongo_repo.fetch_history(flavor)

            raise ValueError(f"Unsupported persistence method: {persistence_method}")


history = HistoryLogger()


