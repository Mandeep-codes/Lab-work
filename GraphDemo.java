import org.jfree.chart.ChartFactory;
import org.jfree.chart.ChartFrame;
import org.jfree.chart.JFreeChart;
import org.jfree.data.category.DefaultCategoryDataset;

public class GraphDemo {
    public static void main(String[] args) {

        DefaultCategoryDataset dataset = new DefaultCategoryDataset();

        dataset.addValue(4950, "Selection", "100");
        dataset.addValue(3800, "Bubble", "100");
        dataset.addValue(2500, "Insertion", "100");

        dataset.addValue(499500, "Selection", "1000");
        dataset.addValue(380000, "Bubble", "1000");
        dataset.addValue(250000, "Insertion", "1000");

        JFreeChart chart = ChartFactory.createLineChart(
                "Comparisons vs Size",
                "Array Size",
                "Comparisons",
                dataset
        );

        ChartFrame frame = new ChartFrame("Sorting Graph", chart);
        frame.pack();
        frame.setVisible(true);
    }
}

