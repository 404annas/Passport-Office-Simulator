import random
from datetime import datetime, timedelta

class QueueSimulator:
    def __init__(self):
        # Data from your PDF
        self.ia_history = [3,3,5,6,6,9,5,3,5,4,8,3,11,6,14,1,12,13,5,11,4,8,11,9,5,10,4,0,8,2,2,6,1,8,1,9,4,2,4,1,3,4,5,2,6,10,7,7,8,8]
        self.service_history = [31,31,32,33,33,24,35,35,36,36,26,37,38,38,38,39,39,40,40,41,41,41,42,42,43,28,43,44,44,44,45,45,34,36,38,40,42,43,35,37,12,15,16,18,19,29,47,48,49,49]

    def predict_next_customers(self, count):
        predictions = []
        
        # Start Settings
        start_hour = 9
        end_hour = 17
        
        current_day = 1
        current_time = datetime.strptime("09:00", "%H:%M")
        server_free_at = datetime.strptime("09:00", "%H:%M")
        
        total_wait_time = 0
        total_system_time = 0
        total_working_minutes = 0

        for i in range(1, count + 1):
            ia = random.choice(self.ia_history)
            service_time = random.choice(self.service_history)
            
            # Potential Arrival
            potential_arrival = current_time + timedelta(minutes=ia)
            
            # Check if after 5:00 PM (17:00)
            if potential_arrival.hour >= end_hour and potential_arrival.minute > 0 or potential_arrival.hour > end_hour:
                # Reset for Next Day
                current_day += 1
                current_time = datetime.strptime("09:00", "%H:%M") + timedelta(minutes=ia)
                server_free_at = datetime.strptime("09:00", "%H:%M")
            else:
                current_time = potential_arrival
            
            # Service Logic
            service_start = max(current_time, server_free_at)
            wait_q = (service_start - current_time).seconds // 60
            
            service_end = service_start + timedelta(minutes=service_time)
            time_s = wait_q + service_time
            
            # Update server status
            server_free_at = service_end
            
            predictions.append({
                "day": current_day,
                "id": i,
                "arrival": current_time.strftime("%I:%M %p"),
                "ia": ia,
                "service": service_time,
                "wait_q": wait_q,
                "time_s": time_s
            })
            
            total_wait_time += wait_q
            total_system_time += time_s

        # Metrics (Based on 8-hour shift per day)
        total_days_duration = current_day * 480 # 8 hours = 480 mins
        
        stats = {
            "avg_wq": round(total_wait_time / count, 2),
            "avg_ws": round(total_system_time / count, 2),
            "lq": round(total_wait_time / total_days_duration, 2),
            "ls": round(total_system_time / total_days_duration, 2)
        }
        
        return predictions, stats