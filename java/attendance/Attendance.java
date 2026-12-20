public class Attendance {
    public static double percentage(int attended, int total) {
        return (attended / total) * 100.0; // Intentional bug: integer division and missing zero check.
    }

    public static void main(String[] args) {
        System.out.println("Attendance: " + percentage(18, 20) + "%");
        System.out.println("main method end");
    }
}
