import grpc
from .generated import glossary_pb2
from .generated import glossary_pb2_grpc


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = glossary_pb2_grpc.GlossaryServiceStub(channel)

        print("=== Все термины ===")
        response = stub.GetAllTerms(glossary_pb2.GetAllTermsRequest())
        for key, term in response.terms.items():
            print(f"{key}: {term.title}")

        print("\n=== Получение термина 'fastapi' ===")
        response = stub.GetTerm(
            glossary_pb2.GetTermRequest(keyword="fastapi")
        )
        print(response.term.title)
        print(response.term.definition)

        print("\n=== Создание нового термина ===")
        new_term = glossary_pb2.Term(
            title="REST API",
            definition=(
                "Архитектурный стиль взаимодействия компонентов распределённой системы "
                "на основе HTTP."
            )
        )
        stub.CreateTerm(
            glossary_pb2.CreateTermRequest(
                keyword="rest-api",
                term=new_term
            )
        )
        print("Термин создан")

        print("\n=== Удаление термина 'rest-api' ===")
        stub.DeleteTerm(
            glossary_pb2.DeleteTermRequest(keyword="rest-api")
        )
        print("Термин удалён")


if __name__ == "__main__":
    run()
