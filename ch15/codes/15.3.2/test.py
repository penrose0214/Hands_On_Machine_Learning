import tensorflow as tf

my_series = [0, 1, 2, 3, 4, 5]
my_dataset = tf.keras.utils.timeseries_dataset_from_array(
    my_series,
    targets=my_series[3:0],
    sequence_length=3,
    batch_size=2
)
print(list(my_dataset))