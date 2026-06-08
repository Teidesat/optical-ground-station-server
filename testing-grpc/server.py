from concurrent import futures
import grpc

import ogss_pb2
import ogss_pb2_grpc


class TelemetryService(
    ogss_pb2_grpc.TelemetryServiceServicer
):

    def StreamTelemetry(self, request_iterator, context):

        count = 0

        for message in request_iterator:
            count += 1

            print(
                f"Message {count}: "
                f"timestamp={message.timestamp}, "
                f"values={list(message.telemetryValues)}"
            )

        print("Client finished streaming")

        return ogss_pb2.TelemetryResponse(
            success=True,
            batchesProcessed=count
        )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    ogss_pb2_grpc.add_TelemetryServiceServicer_to_server(
        TelemetryService(),
        server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    print("Server running on port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()