from minimalcluster import WorkerNode
import sys

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 2500
    authkey = sys.argv[3] if len(sys.argv) > 3 else "mykey"
    nprocs = int(sys.argv[4]) if len(sys.argv) > 4 else 2

    worker = WorkerNode(host, port, authkey, nprocs=nprocs)
    worker.join_cluster()
