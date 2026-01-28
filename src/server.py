from concurrent import futures
import logging
import grpc

from .generated import glossary_pb2
from .generated import glossary_pb2_grpc


class GlossaryService(glossary_pb2_grpc.GlossaryServiceServicer):
    def __init__(self):
        self.data = {
            "backend": glossary_pb2.Term(
                title="Backend",
                definition=(
                    "Серверная часть веб-приложения, отвечающая за обработку HTTP-запросов, "
                    "работу с базами данных, бизнес-логику и интеграцию с внешними сервисами."
                )
            ),
            "backend-framework": glossary_pb2.Term(
                title="Backend-фреймворк",
                definition=(
                    "Программная платформа, предоставляющая инструменты и архитектурные решения "
                    "для разработки серверных веб-приложений."
                )
            ),
            "fastapi": glossary_pb2.Term(
                title="FastAPI",
                definition=(
                    "Современный асинхронный backend-фреймворк для Python, построенный на базе "
                    "Starlette и Pydantic, обеспечивающий высокую производительность."
                ),
                source_link="https://fastapi.tiangolo.com/"
            ),
            "grpc": glossary_pb2.Term(
                title="gRPC",
                definition=(
                    "Высокопроизводительный RPC-фреймворк от Google, использующий Protocol Buffers "
                    "и HTTP/2 для межсервисного взаимодействия."
                ),
                source_link="https://grpc.io/"
            ),
            "docker": glossary_pb2.Term(
                title="Docker",
                definition=(
                    "Платформа контейнеризации, используемая для упаковки, развёртывания "
                    "и масштабирования приложений."
                ),
                source_link="https://www.docker.com/"
            ),
        }

    def GetAllTerms(self, request, context):
        return glossary_pb2.GetAllTermsResponse(terms=self.data)

    def GetTerm(self, request, context):
        if request.keyword not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Термин '{request.keyword}' не найден")
            return glossary_pb2.TermResponse()

        return glossary_pb2.TermResponse(term=self.data[request.keyword])

    def CreateTerm(self, request, context):
        if request.keyword in self.data:
            context.set_code(grpc.StatusCode.ALREADY_EXISTS)
            context.set_details(f"Термин '{request.keyword}' уже существует")
            return glossary_pb2.TermResponse()

        self.data[request.keyword] = request.term
        return glossary_pb2.TermResponse(term=request.term)

    def UpdateTerm(self, request, context):
        if request.keyword not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Термин '{request.keyword}' не найден")
            return glossary_pb2.TermResponse()

        term = self.data[request.keyword]

        if request.definition:
            term.definition = request.definition
        if request.source_link:
            term.source_link = request.source_link

        return glossary_pb2.TermResponse(term=term)

    def DeleteTerm(self, request, context):
        if request.keyword not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Термин '{request.keyword}' не найден")
            return glossary_pb2.TermResponse()

        deleted = self.data.pop(request.keyword)
        return glossary_pb2.TermResponse(term=deleted)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    glossary_pb2_grpc.add_GlossaryServiceServicer_to_server(
        GlossaryService(), server
    )
    server.add_insecure_port("[::]:50051")
    server.start()
    print("gRPC Glossary Server started on port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig()
    serve()
