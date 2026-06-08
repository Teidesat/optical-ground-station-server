import grpc
import time

import ogss_pb2
import ogss_pb2_grpc


def telemetry_generator():
    
    for i in range(5):
        print(f"Sending batch {i}")

        yield ogss_pb2.TelemetryBatch(
            timestamp=time.time_ns(),
            telemetryValues=[
                i * 1.0,
                i * 2.0,
                i * 3.0
            ]
        )

        time.sleep(1)

def run():

    channel = grpc.insecure_channel(
        "localhost:50051"
    )

    stub = ogss_pb2_grpc.TelemetryServiceStub(
        channel
    )

    response = stub.StreamTelemetry(
        telemetry_generator()
    )

    print(
        f"Server received {response.batchesProcessed} messages"
    )

if __name__ == "__main__":
    run()