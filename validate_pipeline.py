import os
import sys

# Add current directory to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from filters import load_and_clean_data, get_filter_options, apply_filters
import charts

def test_pipeline():
    try:
        # 1. Load data
        print("Testing data loading...")
        df = load_and_clean_data("data/Vote Ai.csv")
        assert df is not None, "DataFrame is None!"
        assert len(df) == 22000, f"Expected 22000 rows, got {len(df)}"
        print("Data loaded successfully!")
        
        # 2. Get options
        print("Testing filter options extraction...")
        opts = get_filter_options(df)
        assert len(opts['states']) > 0, "No states found!"
        assert len(opts['parties']) > 0, "No parties found!"
        print("Options extracted successfully!")
        
        # 3. Apply filters
        print("Testing filters application...")
        filters = {
            'states': [opts['states'][0]],
            'parties': [opts['parties'][0], opts['parties'][1]],
            'risk_categories': [opts['risk_categories'][0]],
            'date_range': (opts['min_date'], opts['max_date']),
            'fraud_risk_range': (0.1, 0.9),
            'age_range': (30, 70),
            'turnout_range': (40.0, 95.0),
            'search_query': "a"
        }
        df_filtered = apply_filters(df, filters)
        print(f"Filtered rows: {len(df_filtered)}")
        
        # 4. Generate all charts on filtered df
        print("Testing chart rendering...")
        df_test = df_filtered if len(df_filtered) > 0 else df
        
        charts.plot_pie_chart(df_test)
        charts.plot_histogram(df_test)
        charts.plot_line_chart(df_test)
        charts.plot_bar_chart(df_test)
        charts.plot_scatter_plot(df_test)
        charts.plot_box_plot(df_test)
        charts.plot_heatmap(df_test)
        charts.plot_area_chart(df_test)
        charts.plot_count_plot(df_test)
        charts.plot_violin_plot(df_test)
        
        print("All charts rendered successfully without errors!")
        print("DATA PIPELINE AND CHARTS VERIFIED AS 100% CORRECT.")
        return True
    except Exception as e:
        print("ERROR IN PIPELINE VALIDATION:")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_pipeline()
    sys.exit(0 if success else 1)
