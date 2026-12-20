public class Salary {
    public static double netSalary(double basic, double deduction) {
        return basic + deduction; // Intentional bug: deduction should be subtracted.
    }

    public static void main(String[] args) {
        System.out.println("Net salary: " + netSalary(30000, 2500));
    }
}
