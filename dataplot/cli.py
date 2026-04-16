"""
Command-line interface for dataplot.

Usage:
  dataplot data.csv                              # interactive wizard
  dataplot data.csv -c config.yaml              # use saved config
  dataplot data.csv -c config.yaml -s out.png   # save output
  dataplot data.csv --stats                      # print statistics
  dataplot data.csv --anomaly zscore             # anomaly detection
  dataplot data.csv --fft                        # frequency spectrum
  dataplot data.csv --correlate                  # correlation heatmap
  dataplot data.csv --report                     # generate PDF report
  dataplot --info                                # full documentation
  dataplot --info anomaly                        # specific section
"""

import argparse


def main():
    parser = argparse.ArgumentParser(
        prog="dataplot",
        description="Load data and create plots / run analyses.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument("source", nargs="?", help="Path to data file")
    parser.add_argument("-c", "--config", default=None, help="YAML/JSON config file")
    parser.add_argument("-b", "--backend", choices=["matplotlib", "plotly"], default="matplotlib")
    parser.add_argument("-s", "--save", default=None, help="Output path (.png .pdf .html)")
    parser.add_argument("--stats", action="store_true", help="Print statistics summary")
    parser.add_argument("--anomaly", default=None, metavar="METHOD",
                        help="zscore|iqr|threshold|rolling_std|isolation_forest|lof|dbscan")
    parser.add_argument("--columns", nargs="+", default=None)
    parser.add_argument("--threshold", type=float, default=3.0)
    parser.add_argument("--fft", action="store_true")
    parser.add_argument("--correlate", action="store_true")
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--info", nargs="?", const="all", metavar="SECTION")

    args = parser.parse_args()

    if args.info is not None:
        from dataplot.info.docs import show
        show(args.info)
        return

    if not args.source:
        parser.print_help()
        return

    from dataplot.io.loader import load_data
    df = load_data(args.source)

    if args.stats:
        from dataplot.analysis.functions import statistics
        statistics(df, columns=args.columns)
        return

    if args.anomaly:
        from dataplot.anomaly import detect
        cols = args.columns or list(df.select_dtypes("number").columns)
        result = detect(df, columns=cols, method=args.anomaly, threshold=args.threshold)
        result.summary()
        result.plot(save=args.save)
        if args.report:
            result.report(args.save or "anomaly_report.pdf")
        return

    if args.fft:
        from dataplot.analysis.functions import fft
        cols = args.columns or list(df.select_dtypes("number").columns)
        for col in cols:
            fft(df, y_column=col, save=args.save)
        return

    if args.correlate:
        from dataplot.analysis.functions import correlate
        correlate(df, columns=args.columns, save=args.save)
        return

    if args.report:
        from dataplot.report import generate_report
        from dataplot.config import PlotConfig
        cfg = PlotConfig.from_file(args.config) if args.config else None
        generate_report(df, config=cfg, save=args.save or "report.pdf")
        return

    from dataplot import plot
    plot(args.source, config=args.config, save=args.save, backend=args.backend)


if __name__ == "__main__":
    main()
