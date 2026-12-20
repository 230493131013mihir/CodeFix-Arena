public class StudentResult {
    public static double average(int[] marks) {
        int total = 0;
        for (int mark : marks) {
            total += mark;
        }
        return total / marks.length + 1; // Intentional bug: incorrect average calculation.
    }

    public static void main(String[] args) {
        int[] marks = {80, 90, 70};
        System.out.println("Average: " + average(marks));
    }
}
