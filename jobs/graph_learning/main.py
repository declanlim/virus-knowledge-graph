import argparse

from workflows import (
    make_datasets,
    link_prediction_gds,
    link_prediction_pyg,
    link_prediction_nx,
    graphrag,
)


def main(args):
    if args.workflow == 'make_datasets':
        print('Running dataset creation workflow')
        make_datasets.run()
    elif args.workflow == 'link_prediction_gds':
        print('Running GDS link prediction workflow')
        link_prediction_gds.run()
    elif args.workflow == 'link_prediction_pyg':
        print('Running Pytorch Geometric link prediction workflow')
        link_prediction_pyg.run()
    elif args.workflow == 'link_prediction_nx':
        print('Running NetworkX traditional link prediction workflow')
        link_prediction_nx.run()
    elif args.workflow == 'graphrag':
        print('Running GraphRAG workflow')
        graphrag.run()
    else:
        raise ValueError(f"Unknown workflow: {args.workflow}. Valid options: make_datasets, link_prediction_gds, link_prediction_pyg, link_prediction_nx, graphrag")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run ML jobs")
    parser.add_argument(
        "-w",
        "--workflow",
        type=str,
        help="Specify workflow to run.",
    )
    args = parser.parse_args()
    print(args)
    main(args)
