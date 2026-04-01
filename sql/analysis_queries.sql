Select count(*) AS total_trips
From taxi_trips;

Select
    Round(AVG(fare_amount)::numeric, 2) AS avg_fare,
    Round(AVG(trip_distance)::numeric, 2) AS avg_distance,
    Round(AVG(trip_duration_minutes)::numeric, 2) AS avg_duration_minutes
From taxi_trips;

Select
    payment_type,
    count(*) AS total_trips
From taxi_trips
Group By payment_type
Order By total_trips DESC;

Select
    pickup_hour,
    count(*) AS trip_count
From taxi_trips
Group By pickup_hour
Order By trip_count DESC;

Select
    pickup_location_id,
    count(*) AS trip_count
From taxi_trips
Group By pickup_location_id
Order By trip_count DESC
Limit 10;

Select
    dropoff_location_id,
    count(*) AS trip_count
From taxi_trips
Group By dropoff_location_id
Order By trip_count DESC
Limit 10;

Select
    pickup_hour,
    Round(AVG(tip_amount)::numeric, 2) AS avg_tip
From taxi_trips
Group By pickup_hour
Order By avg_tip DESC;

Select
    pickup_date,
    count(*) AS trip_count
From taxi_trips
Group By pickup_date
Order By pickup_date;

Select
    pickup_location_id,
    Round(AVG(trip_distance)::numeric, 2) AS avg_trip_distance
From taxi_trips
Group By pickup_location_id
Order By avg_trip_distance DESC
Limit 10;

Select
    pickup_hour,
    Round(SUM(total_amount)::numeric, 2) AS total_revenue
From taxi_trips
Group By pickup_hour
Order By total_revenue DESC;

